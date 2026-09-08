# Docker Basics — Complete Guide

---

## Learning Objectives
- Understand Docker concepts (image, container, layer)
- Learn Docker commands and Dockerfile best practices
- Create production-ready Dockerfiles for ML/AI apps
- Know Docker Compose for multi-service dev environments

---

## What is Docker?

```
Docker = Container platform

Containers = Lightweight, isolated environments that share the host OS kernel

Benefits:
- "Works on my machine" → works everywhere
- Fast startup (seconds vs minutes for VMs)
- Small image size (MBs vs GBs)
- Easy deployment & scaling
- Isolated environments per project
```

**Analogy:** Docker is like a shipping container for software — it packages your code, dependencies, and OS config into one portable box that runs the same on any machine.

### Image vs Container
```
Image: Blueprint/template (read-only)
Container: Running instance of an image

Analogy:
- Image = Class definition
- Container = Object instance

One image → many containers
```

---

## Docker Commands

### Image Commands
```bash
docker build -t myapp:latest .
docker images
docker pull python:3.9
docker push myapp:latest
docker rmi myapp:latest
```

### Container Commands
```bash
docker run -d -p 8000:8000 myapp:latest      # detached, port forward
docker run -it python:3.9 bash                 # interactive shell
docker ps                                       # running containers
docker ps -a                                    # all containers
docker stop <container_id>
docker rm <container_id>
docker logs <container_id>
docker logs -f <container_id>                   # follow logs
docker exec -it <container_id> bash             # shell into running container
docker inspect <container_id>                   # full details
docker stats                                    # live resource usage
docker cp <container_id>:/app/log.txt ./        # copy files out
docker network ls                               # list networks
docker volume ls                                 # list volumes
```

### Cleanup Commands
```bash
docker system prune -a          # remove unused images, containers, networks
docker image prune -a           # remove unused images only
docker container prune          # remove stopped containers
```

---

## Dockerfile Deep Dive

### Complete Dockerfile for a FastAPI + ML Model App
```dockerfile
# ---- Build stage ----
FROM python:3.11-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

# ---- Runtime stage ----
FROM python:3.11-slim
WORKDIR /app

# Copy only installed packages from builder
COPY --from=builder /root/.local /root/.local
ENV PATH=/root/.local/bin:$PATH

# Copy application code
COPY app.py .
COPY model.pkl .

# Security: run as non-root
RUN adduser --disabled-password --no-create-home appuser
USER appuser

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
  CMD curl -f http://localhost:8000/health || exit 1

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Key Dockerfile Instructions Explained
```
FROM         Base image
WORKDIR      Working directory (created if missing)
COPY         Copy files from host to image
RUN          Execute command during build
ENV          Set environment variable
EXPOSE       Declare listening port (documentation only)
CMD          Default command to run container
ENTRYPOINT   Always-executed command (CMD args passed to it)
ADD          Like COPY but can handle URLs/tarballs (prefer COPY)
USER         Run as non-root (security)
HEALTHCHECK  Monitor container health
ARG          Build-time variables (not available at runtime)
```

---

## Dockerfile Best Practices

### 1. Use Multi-Stage Builds
```dockerfile
FROM python:3.9 AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --user -r requirements.txt

FROM python:3.9-slim
WORKDIR /app
COPY --from=builder /root/.local /root/.local
COPY . .
ENV PATH=/root/.local/bin:$PATH
CMD ["python", "app.py"]
```

### 2. Minimize Layers
```dockerfile
# ❌ Bad: 3 separate layers
RUN apt-get update
RUN apt-get install -y curl
RUN apt-get clean

# ✅ Good: single combined layer
RUN apt-get update && \
    apt-get install -y --no-install-recommends curl && \
    rm -rf /var/lib/apt/lists/*
```

### 3. Use .dockerignore
```
.git
__pycache__
*.pyc
.env
venv/
node_modules/
*.md
.dockerignore
Dockerfile
```

### 4. Order instructions from least to most frequently changing
```dockerfile
# System deps rarely change (cached longer)
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .    # this layer re-runs when code changes (put last)
```

### 5. Always use slim/non-root
```dockerfile
FROM python:3.11-slim
RUN adduser --disabled-password --no-create-home appuser
USER appuser
```

---

## Docker Networking

```bash
# Default networks: bridge, host, none

# Create custom network
docker network create my-net

# Run containers on same network (communicate by name)
docker run -d --name api --network my-net myapp:latest
docker run -d --name db  --network my-net postgres:14

# From api container: connect to db by hostname "db"
# "postgresql://db:5432/myapp"
```

### Network Types
```
bridge  — default; containers on same host communicate
host    — container shares host network stack (no isolation)
none    — no networking
overlay  — multi-host networking (Swarm/Kubernetes)
```

---

## Docker for ML/AI Workloads

### GPU Support (NVIDIA Container Toolkit)
```bash
# Install nvidia-docker2 on host, then:
docker run --gpus all -it nvidia/cuda:12.1-base nvidia-smi

# In Dockerfile:
# FROM nvidia/cuda:12.1.1-runtime-ubuntu22.04
```

### Typical ML Serving Dockerfile
```dockerfile
FROM pytorch/pytorch:2.1.0-cuda12.1-cudnn8-runtime
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "serve:app", "--host", "0.0.0.0", "--port", "8000"]
```

### docker-compose for ML stack
```yaml
version: '3.8'
services:
  model-api:
    build: .
    ports:
      - "8000:8000"
    volumes:
      - ./models:/app/models   # mount model weights
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              count: 1
              capabilities: [gpu]
    environment:
      - MODEL_PATH=/app/models/model.pkl

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

  monitoring:
    image: prom/prometheus
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml
    ports:
      - "9090:9090"
```

---

## Docker Compose

### docker-compose.yml
```yaml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "8000:8000"
    depends_on:
      db:
        condition: service_healthy
      redis:
        condition: service_started
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/myapp
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 5s
      retries: 3

  db:
    image: postgres:14
    environment:
      POSTGRES_DB: myapp
      POSTGRES_USER: user
      POSTGRES_PASSWORD: password
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U user -d myapp"]
      interval: 5s
      timeout: 5s
      retries: 5

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

volumes:
  postgres_data:
```

### Common Docker Compose Commands
```bash
docker-compose up -d                      # start detached
docker-compose up --build                 # rebuild and start
docker-compose down                       # stop and remove
docker-compose logs -f web                # follow logs for one service
docker-compose exec web bash              # shell into running service
docker-compose ps                         # list services
docker-compose up -d --scale web=3       # scale a service
docker-compose pull                       # pull latest images
docker-compose config                     # validate and show merged config
```

---

## Interview Questions

### Q1: Docker vs VM?
**Answer:** Docker containers share the host OS kernel (lightweight, fast startup, MBs). VMs run a full OS (heavy, GBs, slower startup).

### Q2: What is a Docker image layer?
**Answer:** Each Dockerfile instruction creates a layer. Layers are cached and reusable — rebuilds only redo changed layers.

### Q3: How to reduce Docker image size?
**Answer:** Multi-stage builds, slim base images, `.dockerignore`, combine RUN commands, remove caches, don't install dev tools.

### Q4: What is Docker volume vs bind mount?
**Answer:** Volume: managed by Docker, persistent, portable. Bind mount: maps host path into container (less portable).

### Q5: How to handle secrets in Docker?
**Answer:** Never bake secrets into images. Use Docker secrets, environment variables (at runtime), or secret managers (Vault, AWS SSM).

### Q6: What is Docker Compose used for?
**Answer:** Define and run multi-container apps with a single YAML file. Great for dev environments (app + db + redis).

### Q7: What is a health check in Docker?
**Answer:** A command run periodically to check if the container is functioning. Unhealthy containers can be restarted (with orchestration).

### Q8: What is the difference between CMD and ENTRYPOINT?
**Answer:** `CMD` provides default arguments (overridable at run). `ENTRYPOINT` sets the executable (always runs). Combine: ENTRYPOINT ["python"], CMD ["app.py"].

### Q9: How do you run a GPU-enabled container?
**Answer:** Install nvidia-docker2 on host, then `docker run --gpus all ...`. Use NVIDIA base images in Dockerfile.

### Q10: How do you debug a failing container?
**Answer:** `docker logs <id>`, `docker exec -it <id> bash`, check healthcheck, inspect environment variables, look at Dockerfile layer that changed.

### Q11: What is multi-stage build and why use it?
**Answer:** Multiple FROM instructions in one Dockerfile. Build stage installs deps; runtime stage copies only what's needed → smaller final image.

### Q12: How do you handle persistent data in containers?
**Answer:** Named volumes for databases, bind mounts for local dev, object storage (S3) for large artifacts.

---

## Common Mistakes to Avoid

```dockerfile
# ❌ Mistake 1: Running as root
CMD ["python", "app.py"]  # runs as root
# ✅ Add USER appuser after creating the user

# ❌ Mistake 2: Copying everything before installing deps
COPY . .
RUN pip install -r requirements.txt  # every code change reinstalls!
# ✅ COPY requirements.txt first, then install, then COPY . .

# ❌ Mistake 3: Not using .dockerignore
# Sends .git, node_modules, __pycache__ to daemon → slow build + large image

# ❌ Mistake 4: Exposing secrets in ENV
ENV DB_PASSWORD=secret123  # visible in docker inspect!
# ✅ Pass secrets at runtime: docker run -e DB_PASSWORD=xxx

# ❌ Mistake 5: Multiple RUN commands without && chaining
# Each RUN is a layer; minimize layers for smaller images

# ❌ Mistake 6: Using latest tag in FROM
FROM python:latest  # unpredictable!
# ✅ Pin versions: FROM python:3.11.5-slim
```

---

## Quick Reference Card

```bash
# Build
docker build -t name:tag .

# Run
docker run -d --name X -p 8000:8000 -v /host/path:/container/path name:tag

# Inspect
docker logs X; docker exec -it X bash; docker inspect X

# Compose
docker-compose up -d; docker-compose down; docker-compose logs -f

# Clean
docker system prune -a
```

---

## Summary

```
Concept         Description
──────────────────────────────
Image           Blueprint for containers
Container       Running instance
Dockerfile      Build instructions
Docker Compose  Multi-container apps
Volume          Persistent storage
Network         Container communication
Health Check    Monitor container health

Key for AI Engineer:
- Docker is how you ship ML models to production
- Multi-stage builds + slim images for fast, small deployments
- GPU support via --gpus flag for deep learning serving
- Compose for dev environments with Redis, Postgres, model API
```
