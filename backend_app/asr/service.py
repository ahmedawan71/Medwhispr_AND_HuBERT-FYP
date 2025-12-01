import os
import logging
from typing import Optional

import whisper
import torch

from backend_app.asr.schemas import WhisperModelSize, TranscriptionResponse

logger = logging.getLogger(__name__)


class AmbassadorASRService:
    """Service for handling Whisper audio transcription operations."""

    class WhisperModelLoadError(Exception):
        """Raised when model loading fails."""
        pass

    class TranscriptionError(Exception):
        """Raised when transcription fails."""
        pass

    def __init__(self):
        self._model = None
        self._current_model_size: Optional[WhisperModelSize] = None
        self._device = "cuda" if torch.cuda.is_available() else "cpu"
        logger.info(f"AmbassadorASRService initialized. Using device: {self._device}")

    async def load_model(
        self,
        model_size: WhisperModelSize = WhisperModelSize.BASE
    ) -> None:
        """
        Load the Whisper model.
        
        Args:
            model_size: Size of the Whisper model to load
            
        Raises:
            WhisperModelLoadError: If model loading fails
        """
        try:
            if self._model is None or self._current_model_size != model_size:
                logger.info(f"Loading Whisper model: {model_size.value}")
                self._model = whisper.load_model(
                    model_size.value,
                    device=self._device
                )
                self._current_model_size = model_size
                logger.info(f"Model {model_size.value} loaded successfully")
        except Exception as e:
            logger.error(f"Error loading model: {str(e)}")
            raise self.WhisperModelLoadError(f"Failed to load Whisper model: {str(e)}")

    async def transcribe_audio(
        self,
        audio_path: str,
        model_size: WhisperModelSize = WhisperModelSize.BASE
    ) -> TranscriptionResponse:
        """
        Transcribe WAV audio file to text.
        
        Args:
            audio_path: Path to the WAV audio file
            model_size: Whisper model size to use
            
        Returns:
            TranscriptionResponse with text and metadata
            
        Raises:
            TranscriptionError: If transcription fails
        """
        try:
            # Load model if needed
            await self.load_model(model_size)
            
            logger.info(f"Starting transcription with model {model_size.value}")
            
            # Perform transcription
            result = self._model.transcribe(audio_path, verbose=False)
            
            logger.info("Transcription completed successfully")
            
            # Calculate duration
            duration = 0.0
            if "segments" in result and result["segments"]:
                duration = result["segments"][-1]["end"]
            
            return TranscriptionResponse(
                text=result["text"].strip(),
                language=result.get("language", "unknown"),
                duration=duration,
                model_used=model_size.value
            )
            
        except self.WhisperModelLoadError:
            raise
        except Exception as e:
            logger.error(f"Transcription error: {str(e)}")
            raise self.TranscriptionError(f"Transcription failed: {str(e)}")

    async def get_model_info(self) -> dict:
        """
        Get information about the currently loaded model.
        
        Returns:
            Dictionary containing model information
        """
        return {
            "model_loaded": self._model is not None,
            "model_size": self._current_model_size.value if self._current_model_size else None,
            "device": self._device
        }