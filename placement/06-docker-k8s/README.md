# 06 — Docker, K8s & Cloud (10 chapters)

## Key Files

| File | Purpose |
|------|---------|
| `practice/Dockerfile` | Containerize a FastAPI app |
| `practice/docker-compose.yml` | App + DB + Redis |
| `practice/deploy.yaml` | Kubernetes deployment |
| `practice/service.yaml` | K8s service |

## Dockerfile Template

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0"]
```

## Commands

```powershell
docker build -t myapp .
docker-compose up -d
kubectl apply -f deploy.yaml
```
