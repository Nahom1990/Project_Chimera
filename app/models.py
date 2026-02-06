from pydantic import BaseModel
from datetime import datetime
from typing import List

class TrendSignal(BaseModel):
    trend_id: str
    timestamp: datetime
    platform: str
    keywords: List[str]
    momentum_score: float
    sentiment_confidence: float
    vibe_score: float

    def is_actionable(self):
        pass
