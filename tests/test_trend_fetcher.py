import pytest
from datetime import datetime
from pydantic import ValidationError
from app.models import TrendSignal

@pytest.fixture
def base_signal():
    return {
        "trend_id": "test-uuid",
        "timestamp": datetime.now(),
        "platform": "moltbook",
        "keywords": ["test"],
        "momentum_score": 0.9,
        "sentiment_confidence": 0.9,
        "vibe_score": 0.85
    }

@pytest.mark.red_phase
def test_vibe_score_threshold_pass(base_signal):
    """Test that a signal with vibe_score > 0.8 is actionable."""
    signal = TrendSignal(**base_signal) # vibe_score is 0.85 in base
    assert signal.is_actionable() is True

@pytest.mark.red_phase
def test_vibe_score_threshold_fail(base_signal):
    """Test that a signal with vibe_score <= 0.8 is NOT actionable."""
    base_signal['vibe_score'] = 0.75
    signal = TrendSignal(**base_signal)
    assert signal.is_actionable() is False

@pytest.mark.red_phase
def test_vibe_score_range_validation(base_signal):
    """Test that vibe_score must be between 0.0 and 1.0."""
    # Test > 1.0
    with pytest.raises(ValidationError):
        TrendSignal(**{**base_signal, "vibe_score": 1.1})
    
    # Test < 0.0
    with pytest.raises(ValidationError):
        TrendSignal(**{**base_signal, "vibe_score": -0.1})

@pytest.mark.red_phase
def test_trend_signal_immutability(base_signal):
    """Test that TrendSignal is immutable (frozen)."""
    signal = TrendSignal(**base_signal)
    with pytest.raises((ValidationError, TypeError)):
        signal.trend_id = "new-id"
