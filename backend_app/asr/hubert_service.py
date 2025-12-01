import logging
import os
from typing import Optional

from transformers import pipeline

from backend_app.asr.schemas import TranscriptionResponse

logger = logging.getLogger(__name__)


class HubertASRService:
    """ASR service using HuBERT-based Hugging Face models.

    Supports HuBERT models such as:
    - facebook/hubert-large-ls960-ft
    - ntu-spml/distilhubert
    """

    class ModelLoadError(Exception):
        pass

    class TranscriptionError(Exception):
        pass

    def __init__(
        self,
        model_name: str = "facebook/hubert-large-ls960-ft",
        use_auth_token: Optional[str] = None,
    ):
        self._model_name = model_name
        self._use_auth_token = use_auth_token or os.environ.get("HF_AUTH_TOKEN")
        self._pipe = None

        logger.info(f"HubertASRService initialized (model={self._model_name})")

    def load_model(self):
        """Load HuBERT HF ASR model (pipeline)."""
        try:
            logger.info(f"Loading HuBERT pipeline for {self._model_name}")

            self._pipe = pipeline(
                "automatic-speech-recognition",
                model=self._model_name,
                use_auth_token=self._use_auth_token,
            )

            logger.info("HuBERT pipeline loaded successfully")

        except Exception as e:
            logger.exception("Failed to load HuBERT model")
            raise self.ModelLoadError(str(e))

    def transcribe(self, audio_path: str) -> TranscriptionResponse:
        """Transcribe audio using HuBERT pipeline."""
        if self._pipe is None:
            self.load_model()

        try:
            logger.info(f"Running HuBERT ASR on {audio_path}")
            result = self._pipe(audio_path)
            text = result.get("text") if isinstance(result, dict) else str(result)

            return TranscriptionResponse(
                text=text.strip(),
                language="unknown",
                duration=0.0,
                model_used=self._model_name,
            )

        except Exception as e:
            logger.exception("HuBERT transcription failed")
            raise self.TranscriptionError(str(e))

    def get_model_info(self) -> dict:
        return {
            "model_loaded": self._pipe is not None,
            "model_name": self._model_name,
        }
