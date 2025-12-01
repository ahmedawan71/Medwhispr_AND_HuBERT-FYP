FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 \
    APP_HOME=/app \
    VENV_PATH=/opt/venv

# --- Install system libraries Whisper and NumPy require ---
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    ffmpeg \
    libsndfile1 \
    libgfortran5 \
    libopenblas-dev \
    liblapack-dev \
    libomp-dev \
    libstdc++6 \
    ca-certificates && \
    rm -rf /var/lib/apt/lists/*

WORKDIR ${APP_HOME}

COPY requirements.txt .

# --- Create virtual env & install packages ---
RUN python -m venv ${VENV_PATH} && \
    ${VENV_PATH}/bin/pip install --upgrade pip wheel setuptools && \
    # Install PyTorch CPU wheels first
    ${VENV_PATH}/bin/pip install torch==2.1.2+cpu torchaudio==2.1.2+cpu \
        -f https://download.pytorch.org/whl/torch_stable.html && \
    # Install the rest of your Python deps
    ${VENV_PATH}/bin/pip install -r requirements.txt && \
    useradd -m fastapi-user

COPY . ${APP_HOME}
RUN chown -R fastapi-user:fastapi-user ${APP_HOME}

ENV PATH="${VENV_PATH}/bin:$PATH"

USER fastapi-user

EXPOSE 5654

CMD ["uvicorn", "backend_app:app", "--host", "0.0.0.0", "--port", "5654", "--workers", "1"]