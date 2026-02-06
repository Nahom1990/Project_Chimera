import pytest
from decimal import Decimal
from uuid import uuid4
from pydantic import ValidationError
from app.skills.governance import BudgetCheck, GovernanceVerdict
from app.skills.synthesis import AssetRequest

@pytest.mark.red_phase
def test_governance_budget_limit():
    """Test that a budget exceeding $10.00 raises a validation error."""
    with pytest.raises(ValueError, match="exceeds hard cap"):
        BudgetCheck(estimated_cost=Decimal("15.00"))

@pytest.mark.red_phase
def test_governance_negative_budget():
    """Test that a negative budget raises a validation error."""
    with pytest.raises(ValueError):
        BudgetCheck(estimated_cost=Decimal("-1.00"))

@pytest.mark.red_phase
def test_governance_approval_hash():
    """Verify that the ledger hash is a valid 64-char SHA-256 string."""
    # We attempt to create a verdict with an invalid hash (short) and expect failure
    # assuming the model enforces length=64
    with pytest.raises(ValidationError):
        GovernanceVerdict(
            verdict="APPROVED",
            reasoning="Valid",
            approved_cost=Decimal("5.00"),
            ledger_hash="short_hash",
            broadcast_signature="valid_sig"
        )

@pytest.mark.red_phase
def test_synthesis_input_validation():
    """Test that AssetRequest ensures source_url is a valid valid URL."""
    with pytest.raises(ValidationError):
        AssetRequest(
            task_id=uuid4(),
            target_trend=uuid4(),
            source_url="not-a-url",
            creative_angle="test"
        )
    
    # Also test valid URL passes (if skeleton allows instantiation)
    # verify strictly public URLs if logic required, but for now simple structure check
