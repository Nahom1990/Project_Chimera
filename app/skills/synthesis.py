from pydantic import BaseModel, HttpUrl
from uuid import UUID

class AssetRequest(BaseModel):
    task_id: UUID
    target_trend: UUID
    source_url: HttpUrl
    creative_angle: str
