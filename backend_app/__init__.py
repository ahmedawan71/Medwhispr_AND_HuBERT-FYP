import json
import logging
from fastapi import Depends, FastAPI, HTTPException, Request
from contextlib import asynccontextmanager
from fastapi import security
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from prometheus_fastapi_instrumentator import Instrumentator

################### ROUTER IMPORTS #########################
from backend_app.asr.routes import asr_router


@asynccontextmanager
async def life_span(app: FastAPI):
    yield


version = "1.1"

app = FastAPI(
    title="TestAPI",
    description="This is a test interface for testing Fast API",
    version=version,
    lifespan=life_span,
    # docs_url=None,
    # redoc_url=None,
    # openapi_url=None,
    swagger_ui_parameters={
        "defaultModelsExpandDepth": -1,
        "displayRequestDuration": True,
        "docExpansion": "none",
    }
    # simply comment out from docs till openapi to re-activate the docs. in prod always turn off the comments.
)


# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

Instrumentator(
    should_group_status_codes=False,
    should_ignore_untemplated=False,
).instrument(app).expose(
    app,
    endpoint="/met112ttupm231iop/tem112ttupm241qtpg",
    include_in_schema=False
)

logger = logging.getLogger("uvicorn.error")

# ENDPOINT_PREFIXES = ("/submit_quiz", "/user-data")
ENDPOINT_PREFIXES = ("/user-data")

# @app.middleware("http")
# async def log_errors(request: Request, call_next):
#     response = await call_next(request)
#     if (
#         response.status_code >= 500
#         and request.url.path.startswith(ENDPOINT_PREFIXES)
#     ):
#         body = await request.body()
#         logger.error(
#             f"500 Error - {request.method} {request.url} "
#             f"Body: {body.decode(errors='ignore')}"
#         )
#     return response


@app.middleware("http")
async def log_errors(request: Request, call_next):
    response = await call_next(request)

    if (
        response.status_code >= 500
        and request.url.path.startswith(ENDPOINT_PREFIXES)
    ):
        try:
            body = await request.body()
            body_str = body.decode(errors="ignore")
        except Exception:
            body_str = "<could not decode>"

        log_data = {
            "level": "error",
            "event": "500_error",
            "method": request.method,
            "url": str(request.url),
            "path": request.url.path,
            "status_code": response.status_code,
            "body": body_str,
        }

        logger.error(json.dumps(log_data))

    return response

# Include Routers
app.include_router(asr_router, prefix="/asr", tags=["ASR"])
