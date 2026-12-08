FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    TORCH_HOME=/var/data/torch \
    ISLAMIC_ART_INDEX_DIR=/var/data/index

RUN apt-get update && apt-get install -y --no-install-recommends \
    git ca-certificates libgomp1 libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY web_requirements.txt ./web_requirements.txt
RUN python -m pip install --upgrade pip && python -m pip install -r web_requirements.txt

COPY . .
EXPOSE 8000
CMD uvicorn webapp.main:app --host 0.0.0.0 --port $PORT
