# ⚡ Skill: Trend Pulse (The Sensor)

## Description
This skill connects to the OpenClaw TCP stream to detect high-velocity trends on MoltBook. It filters noise and returns only validated "High Vibe" signals.

## Interface Contract

### Input
- **Source:** OpenClaw TCP Stream (Port 18789)
- **Protocol:** JSON over TCP
- **Query:** `TREND_QUERY` packet

### Pydantic Models (Source Code)

```python
from pydantic import BaseModel, Field, conlist, validator
from datetime import datetime
from typing import Optional

class TrendInput(BaseModel):
    """
    Input schema for the raw TCP stream connection.
    """
    raw_stream_id: str
    socket_origin: int = Field(default=18789, const=True)
    timeout_ms: int = 5000

class TrendSignal(BaseModel):
    """
    Represents a validated trend signal from the OpenClaw network.
    """
    trend_id: str = Field(..., description="Unique UUID for the trend event")
    timestamp: datetime = Field(default_factory=datetime.now)
    platform: str = Field(..., pattern="^(moltbook|youtube|twitter)$")
    
    # Core Metrics
    keywords: list[str] = Field(..., min_items=1)
    momentum_score: float = Field(..., ge=0.0, le=1.0, description="Velocity of trend growth")
    sentiment_confidence: float = Field(..., ge=0.0, le=1.0)
    
    # The Critical Metric
    vibe_score: float = Field(..., ge=0.0, le=1.0, description="Composite virality score")

    def is_actionable(self) -> bool:
        """
        Determines if the trend is hot enough to wake the Worker.
        STRICT RULE: Only trends with Vibe Score > 0.8 are actionable.
        """
        return self.vibe_score > 0.8

class TrendResponse(BaseModel):
    signals: list[TrendSignal]
    scan_id: str
```

### Logic
The Planner Agent uses this skill to calculate a **Vibe Score** for incoming potential trends.

**Threshold:** `vibe_score > 0.8` (Line 36 in source block above)

### Edge Case Handling

1.  **TCP Connection Timeout:**
    *   **Scenario:** OpenClaw gateway does not respond within `timeout_ms`.
    *   **Handling:** Raise `ConnectionError`. Fallback to local cache of last known trends. Log warning to `system_events`.

2.  **Malformed JSON Stream:**
    *   **Scenario:** Bytes received cannot be parsed into `TrendSignal`.
    *   **Handling:** Discard individual packet. Log `ValidationError` with snippet of raw bytes for debugging. Do not crash the listener.

3.  **Ambiguous Vibe Score:**
    *   **Scenario:** `vibe_score` is exactly 0.8.
    *   **Handling:** Treat as **non-actionable** (Strict strictly greater than).

### Output
- **Success:** Returns a `TrendSignal` object if validated.
- **Failure:** Returns `None` (log only) if `vibe_score <= 0.8`.
