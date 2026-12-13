# 3-stage deploy image for the tiny GPT API.
# Build:   docker build -t tiny-gpt-api .
# Run:     docker run -p 8000:8000 tiny-gpt-api
# The CPU-only torch wheel keeps the image small (~1.5GB); for a 7B model you
# would swap in a GPU base image + vLLM.

FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cpu torch
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY tokenizer.py tiny_gpt.py lora.py serve.py ./
COPY artifacts/ ./artifacts/

EXPOSE 8000

CMD ["uvicorn", "serve:app", "--host", "0.0.0.0", "--port", "8000"]