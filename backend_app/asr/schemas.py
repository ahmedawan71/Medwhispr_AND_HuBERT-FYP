from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field


class WhisperModelSize(str, Enum):
    """Available Whisper model sizes."""
    TINY = "tiny"
    BASE = "base"
    SMALL = "small"
    MEDIUM = "medium"
    LARGE = "large"


class TranscriptionResponse(BaseModel):
    """Response model for transcription."""
    text: str
    language: str
    duration: float
    model_used: str


class HealthCheckResponse(BaseModel):
    """Health check response."""
    status: str
    model_loaded: bool
    model_size: Optional[str] = None
    device: str