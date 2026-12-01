FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/
COPY data_lake/processed/ ./data_lake/processed/

EXPOSE 11435

CMD ["python", "-m", "src.proxy_cvm", "--host", "0.0.0.0", "--port", "11435"]
