import os
import tempfile
import logging
from typing import Optional

from fastapi import APIRouter, File, UploadFile, Form, HTTPException, status, Query

from backend_app.asr.service import AmbassadorASRService
from backend_app.asr.hf_service import HFASRService
from backend_app.asr.hubert_service import HubertASRService
from backend_app.asr.schemas import (
    WhisperModelSize,
    TranscriptionResponse,
    HealthCheckResponse
)

logger = logging.getLogger(__name__)

asr_router = APIRouter()
asr_service = AmbassadorASRService()
hf_service = HFASRService(use_pipeline=True)
hubert_service = HubertASRService()

# Maximum file size (100 MB)
MAX_FILE_SIZE = 100 * 1024 * 1024


@asr_router.post(
    "/transcribe",
    response_model=TranscriptionResponse,
    status_code=status.HTTP_200_OK,
    summary="Transcribe audio to text",
    description="""
        Transcribe a WAV audio file to text using Whisper.
        
        **Input:**
        - WAV audio file (max 100MB)
        - Optional model size (default: base)
        
        **Output:**
        - Transcribed text
        - Detected language
        - Audio duration
        - Model used
        
        **Available models (ordered by accuracy/speed tradeoff):**
        - tiny: Fastest, least accurate
        - base: Good balance (default)
        - small: Better accuracy
        - medium: High accuracy
        - large: Best accuracy, slowest
    """
)
async def transcribe_audio(
    file: UploadFile = File(..., description="WAV audio file to transcribe"),
    model_size: Optional[WhisperModelSize] = Form(
        default=WhisperModelSize.BASE,
        description="Whisper model size"
    )
):
    temp_file_path = None
    
    try:
        # Read file content
        content = await file.read()
        file_size = len(content)
        
        # Validate file size
        if file_size > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                detail=f"File too large. Maximum size: {MAX_FILE_SIZE / (1024*1024):.0f}MB"
            )
        
        # Check if it's a WAV file
        if not file.filename.lower().endswith('.wav'):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Only WAV files are supported"
            )
        
        logger.info(f"Received file: {file.filename} ({file_size} bytes)")
        
        # Save uploaded file to temporary location
        with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as temp_file:
            temp_file.write(content)
            temp_file_path = temp_file.name
        
        # Perform transcription
        result = await asr_service.transcribe_audio(
            audio_path=temp_file_path,
            model_size=model_size
        )
        
        logger.info(f"Transcription successful: {result.text[:50]}...")
        return result
        
    except AmbassadorASRService.WhisperModelLoadError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
    except AmbassadorASRService.TranscriptionError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An unexpected error occurred: {str(e)}"
        )
    finally:
        # Clean up temporary file
        if temp_file_path and os.path.exists(temp_file_path):
            try:
                os.unlink(temp_file_path)
            except Exception as e:
                logger.warning(f"Failed to delete temp file: {str(e)}")



@asr_router.post(
    "/transcribe-hf",
    response_model=TranscriptionResponse,
    status_code=status.HTTP_200_OK,
    summary="Transcribe audio with Hugging Face model",
    description="Transcribe a WAV audio file using a Hugging Face transformer model (pipeline)"
)
async def transcribe_audio_hf(
    file: UploadFile = File(..., description="WAV audio file to transcribe with HF model"),
    use_pipeline: Optional[bool] = Query(True, description="Use HF pipeline high-level API"),
    model_name: Optional[str] = Query(None, description="Hugging Face model repo id (overrides default)")
):
    temp_file_path = None

    try:
        content = await file.read()
        file_size = len(content)

        if file_size > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                detail=f"File too large. Maximum size: {MAX_FILE_SIZE / (1024*1024):.0f}MB"
            )

        if not file.filename.lower().endswith('.wav'):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Only WAV files are supported"
            )

        with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as temp_file:
            temp_file.write(content)
            temp_file_path = temp_file.name

        # Configure service if a model_name or pipeline choice was provided
        if model_name:
            hf_service._model_name = model_name
        hf_service._use_pipeline = use_pipeline

        # Transcribe
        result = hf_service.transcribe(temp_file_path)
        return result

    except HFASRService.ModelLoadError as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
    except HFASRService.TranscriptionError as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Unexpected HF error: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"An unexpected error occurred: {str(e)}")
    finally:
        if temp_file_path and os.path.exists(temp_file_path):
            try:
                os.unlink(temp_file_path)
            except Exception as e:
                logger.warning(f"Failed to delete temp file: {str(e)}")


@asr_router.post(
    "/hubert/transcribe",
    response_model=TranscriptionResponse,
    status_code=status.HTTP_200_OK,
    summary="Transcribe audio with HuBERT (HF)",
    description="Transcribe a WAV audio file using a HuBERT Hugging Face model via pipeline"
)
async def transcribe_audio_hubert(
    file: UploadFile = File(..., description="WAV audio file to transcribe with HuBERT"),
):
    temp_file_path = None

    try:
        content = await file.read()
        file_size = len(content)

        if file_size > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                detail=f"File too large. Maximum size: {MAX_FILE_SIZE / (1024*1024):.0f}MB"
            )

        if not file.filename.lower().endswith('.wav'):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Only WAV files are supported"
            )

        with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as temp_file:
            temp_file.write(content)
            temp_file_path = temp_file.name

        result = hubert_service.transcribe(temp_file_path)
        return result

    except HubertASRService.ModelLoadError as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
    except HubertASRService.TranscriptionError as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Unexpected HuBERT error: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"An unexpected error occurred: {str(e)}")
    finally:
        if temp_file_path and os.path.exists(temp_file_path):
            try:
                os.unlink(temp_file_path)
            except Exception as e:
                logger.warning(f"Failed to delete temp file: {str(e)}")


@asr_router.get(
    "/health",
    response_model=HealthCheckResponse,
    summary="Health check for ASR service"
)
async def health_check():
    """
    Check the health status of the Whisper ASR service.
    
    Returns information about model status and device being used.
    """
    try:
        model_info = await asr_service.get_model_info()
        return HealthCheckResponse(
            status="healthy",
            model_loaded=model_info["model_loaded"],
            model_size=model_info["model_size"],
            device=model_info["device"]
        )
    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Service unhealthy: {str(e)}"
        )


# @asr_router.post(
#     "/load-model/{model_size}",
#     summary="Pre-load Whisper model"
# )
# async def load_model(model_size: WhisperModelSize):
#     """
#     Pre-load a specific Whisper model.
    
#     Useful for warming up the service before first transcription to avoid
#     cold start delays.
#     """
#     try:
#         await asr_service.load_model(model_size)
#         return {
#             "message": f"Model {model_size.value} loaded successfully",
#             "model_size": model_size.value
#         }
#     except AmbassadorASRService.WhisperModelLoadError as e:
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail=str(e)
#         )
#     except Exception as e:
#         logger.error(f"Unexpected error loading model: {str(e)}")
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail=f"Failed to load model: {str(e)}"
#         )