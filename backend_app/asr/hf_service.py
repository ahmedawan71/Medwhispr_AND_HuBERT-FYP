import logging
import os
from typing import Optional

from transformers import pipeline, AutoProcessor, AutoModelForSpeechSeq2Seq

from backend_app.asr.schemas import TranscriptionResponse

logger = logging.getLogger(__name__)


class HFASRService:
    """Service for handling Hugging Face transformer-based ASR models.

    Supports two loading modes:
    - High-level `pipeline("automatic-speech-recognition")`
    - Low-level `AutoProcessor` + `AutoModelForSpeechSeq2Seq`

    The model name passed should be a valid HF model repo id (e.g. "mahwizzzz/medwhishper").
    """

    class ModelLoadError(Exception):
        pass

    class TranscriptionError(Exception):
        pass

    def __init__(self, use_pipeline: bool = True, model_name: str = "mahwizzzz/medwhishper", use_auth_token: Optional[str] = None):
        self._use_pipeline = use_pipeline
        self._model_name = model_name
        self._use_auth_token = use_auth_token or os.environ.get("HF_AUTH_TOKEN")

        self._pipe = None
        self._processor = None
        self._model = None

        logger.info(f"HFASRService initialized (pipeline={self._use_pipeline}, model={self._model_name})")

    def load_model(self):
        """Load model according to configured mode.

        Raises ModelLoadError on failure.
        """
        try:
            if self._use_pipeline:
                logger.info(f"Loading HF pipeline for {self._model_name}")
                # If model repo is private, pass use_auth_token
                self._pipe = pipeline(
                    "automatic-speech-recognition",
                    model=self._model_name,
                    use_auth_token=self._use_auth_token,
                )
                logger.info("Pipeline loaded successfully")
            else:
                logger.info(f"Loading HF processor/model for {self._model_name}")
                self._processor = AutoProcessor.from_pretrained(
                    self._model_name,
                    use_auth_token=self._use_auth_token,
                )
                self._model = AutoModelForSpeechSeq2Seq.from_pretrained(
                    self._model_name,
                    use_auth_token=self._use_auth_token,
                )
                logger.info("Processor and model loaded successfully")

        except Exception as e:
            logger.exception("Failed to load HF model")
            raise self.ModelLoadError(str(e))

    def transcribe(self, audio_path: str) -> TranscriptionResponse:
        """Transcribe an audio file using the loaded HF model.

        Returns a TranscriptionResponse.
        """
        if self._use_pipeline:
            if self._pipe is None:
                self.load_model()

            try:
                logger.info(f"Running pipeline ASR on {audio_path}")
                result = self._pipe(audio_path)
                # pipeline returns dict with 'text' and sometimes 'chunks' or 'scores'
                text = result.get("text") if isinstance(result, dict) else str(result)
                return TranscriptionResponse(text=text.strip(), language="unknown", duration=0.0, model_used=self._model_name)
            except Exception as e:
                logger.exception("Pipeline transcription failed")
                raise self.TranscriptionError(str(e))

        # Low-level path: processor + model
        if self._processor is None or self._model is None:
            self.load_model()

        try:
            # The low-level flow depends on audio decoding which is model/processor-specific.
            # Use the pipeline path for simplicity. If you need the low-level path, implement
            # audio reading (e.g. with soundfile) and processing according to the processor API.
            raise NotImplementedError("Low-level processor+model transcription not implemented; use pipeline mode")
        except Exception as e:
            logger.exception("Low-level transcription failed")
            raise self.TranscriptionError(str(e))

    def get_model_info(self) -> dict:
        return {
            "model_loaded": (self._pipe is not None) or (self._processor is not None and self._model is not None),
            "model_name": self._model_name,
            "use_pipeline": self._use_pipeline,
        }
