# 🏭 Skill: Asset Synthesis (The Worker)

## Description
This skill orchestrates the creation of media assets. It takes a raw trend signal and a source URL, then uses Pydantic-AI to drive FFmpeg and other tools to produce a finished video asset.

## Interface Contract

### Input
- **Trend Signal:** Validated `TrendSignal` object.
- **Source Material:** YouTube URL or Raw Text.

### Pydantic Models (Source Code)

```python
from pydantic import BaseModel, HttpUrl, DirectoryPath, Field
from uuid import UUID
from enum import Enum

class MediaType(str, Enum):
    VIDEO = "video"
    IMAGE = "image"
    TEXT = "text"

class AssetRequest(BaseModel):
    """
    Request payload to initiate asset synthesis.
    """
    task_id: UUID
    target_trend: UUID
    source_url: HttpUrl
    creative_angle: str
    target_duration: int = Field(default=60, le=120)

class AssetManifest(BaseModel):
    """
    Metadata for the synthesized asset.
    """
    asset_id: UUID
    file_path: str = Field(..., pattern=r"^/staging/.*\.mp4$")
    media_type: MediaType
    duration_seconds: float
    file_size_mb: float
    
    # Content Provenance
    source_attribution: HttpUrl
    generated_by_agent: str
    
    # Technical Metadata
    resolution: str = "1080p"
    codec: str = "h264"
```

### Logic
Uses **Pydantic-AI** to orchestrate the synthesis pipeline:
1.  **Transcription:** Extract text/audio from source.
2.  **Clipping:** Identify viral segments based on trend keywords.
3.  **Composition:** Assemble segments into a new narrative.

**Output Location:** `/staging/` (Read-Only to other agents until finalized)

### Edge Case Handling

1.  **YouTube API 403/Ratestrict:**
    *   **Scenario:** Source URL cannot be scraped due to platform blocks.
    *   **Handling:** Catch `HTTPError`. Automatically retry with alternative `ytdl` instance or proxy. If fail, mark Task as `FAILED_SOURCE_ACCESS`.

2.  **FFmpeg Encode Failure:**
    *   **Scenario:** Processing crashes/hangs on corrupt frames.
    *   **Handling:** Timeout after 300s. Cleanup temp files in `/staging/`. Return `SynthesisError` to Judge.

3.  **Empty Transcription:**
    *   **Scenario:** Source video has no dialogue.
    *   **Handling:** Fallback to visual-only synthesis mode (music overlay + dynamic captions).

### Output
- **Success:** Returns `AssetManifest` pointing to the file in `/staging/`.
- **Failure:** Raises `SynthesisError` if Ffmpeg fails or file is empty.
