---

## FILE 9: `Dockerfile`

```dockerfile
# Dockerfile
# Al-Kafi Al-Wafi — NMAS Medical Education System
# Multi-stage build for production deployment

# ============================================================
# STAGE 1: Base
# ============================================================
FROM python:3.11-slim AS base

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# ============================================================
# STAGE 2: Dependencies
# ============================================================
FROM base AS dependencies

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# ============================================================
# STAGE 3: Application
# ============================================================
FROM base AS application

COPY --from=dependencies /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --from=dependencies /usr/local/bin /usr/local/bin

COPY app.py .
COPY nmas_router.py .
COPY config/ ./config/
COPY modes/ ./modes/
COPY sections/ ./sections/
COPY engines/ ./engines/
COPY quality/ ./quality/
COPY clients/ ./clients/
COPY integrations/ ./integrations/
COPY database/ ./database/
COPY workflow/ ./workflow/
COPY session/ ./session/
COPY locales/ ./locales/
COPY utils/ ./utils/
COPY tests/ ./tests/
COPY docs/ ./docs/

RUN mkdir -p .streamlit data logs

RUN chmod -R 755 /app

HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8501/_stcore/health')" || exit 1

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
