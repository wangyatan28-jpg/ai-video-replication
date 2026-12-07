from pydantic import BaseModel, Field

class BoundingBox(BaseModel):
    x: int = Field(ge=0)
    y: int = Field(ge=0)
    width: int = Field(gt=0)
    height: int = Field(gt=0)

class TextItem(BaseModel):
    text: str
    confidence: float = Field(ge=0, le=1)
    bbox_pixels: BoundingBox

class SceneSegment(BaseModel):
    scene_id: int = Field(ge=1)
    start_seconds: float = Field(ge=0)
    end_seconds: float = Field(gt=0)
    duration_seconds: float = Field(gt=0)

class TimelineFrame(BaseModel):
    timestamp_seconds: float = Field(ge=0)
    storage_key: str
    text_items: list[TextItem] = []

class ReferenceAnalysis(BaseModel):
    filename: str
    duration_seconds: float = Field(ge=0)
    scene_segments: list[SceneSegment] = []
    keyframes: list[TimelineFrame] = []
    analysis_status: str
