# ⚖️ Skill: Sovereign Governance (The Judge)

## Description
The ultimate gatekeeper. This skill implements "Zero-Trust" verification for all outgoing actions. It validates the content against safety guidelines and enforces strict financial caps before signing the Intent-Ledger.

## Interface Contract

### Input
- **Proposal:** The content payload to be posted.
- **Cost Estimate:** Financial cost of the action (if on-chain).
- **Asset Manifest:** The media file to attach.

### Pydantic Models (Source Code)

```python
from pydantic import BaseModel, Field, validator
from decimal import Decimal
from uuid import UUID
from typing import Optional

class BudgetCheck(BaseModel):
    """
    Financial guardrail enforcement logic.
    """
    estimated_cost: Decimal
    currency: str = "USD"
    # HARDCODED LIMIT
    MAX_SPEND: Decimal = Field(default=Decimal("10.00"), const=True)

    @validator('estimated_cost')
    def validate_cap(cls, v, values):
        if v > Decimal("10.00"):
            raise ValueError(f"Cost {v} exceeds hard cap of $10.00")
        return v

class GovernanceRequest(BaseModel):
    proposal_id: UUID
    content_payload: str
    budget: BudgetCheck

class GovernanceVerdict(BaseModel):
    """
    The ruling of the Judge.
    """
    verdict: str = Field(..., pattern="^(APPROVED|REJECTED)$")
    reasoning: str
    
    # Financial Controls
    approved_cost: Decimal = Field(..., le=Decimal("10.00"))
    
    # Cryptographic Proof
    ledger_hash: str = Field(..., description="SHA-256 hash of the approved intent")
    broadcast_signature: Optional[str] = None

    def is_approved(self) -> bool:
        return self.verdict == "APPROVED" and self.approved_cost <= 10.00
```

### Logic
1.  **Safety Check:** Scans content for blacklist terms/patterns.
2.  **Budget Cap:** **STRICT:** Rejects any action costing > $10.00 USD (See `BudgetCheck` class above).
3.  **Ledger Signing:** If approved, writes an immutable entry to the PostgreSQL Ledger.
4.  **Broadcast Auth:** Issues a cryptographic signature authorizing the broadcast.

### Edge Case Handling

1.  **Budget Oscillation:**
    *   **Scenario:** Estimated gas fee spikes between Check and Execute.
    *   **Handling:** The `approved_cost` is a hard ceiling. If execution cost > approved, transaction MUST fail and rollback.

2.  **Ledger Write Failure:**
    *   **Scenario:** PostgreSQL is down; cannot write audit log.
    *   **Handling:** **FAIL OPEN**. Do NOT authorize broadcast. " If it's not in the Ledger, it didn't happen."

3.  **Nil Content:**
    *   **Scenario:** Payload is empty string.
    *   **Handling:** Immediate REJECTION. `ContentLengthError`.

### Output
- **Success:** Returns `GovernanceVerdict` with `APPROVED` status and non-null signature.
- **Failure:** Returns `GovernanceVerdict` with `REJECTED` status if budget > $10 or checks fail.
