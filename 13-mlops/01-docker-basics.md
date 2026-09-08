# Docker Basics

---

## Learning Objectives
- Understand Docker concepts
- Learn Docker commands
- Create Dockerfiles
- Run containers

---

## What is Docker?

```
Docker = Container platform

Containers = Lightweight, isolated environments

Benefits:
- Consistent environments
- Easy deployment
- Scalable
- Portable
```

---

## Key Concepts

### Image vs Container
```
Image: Blueprint (template)
Container: Running instance of image

Analogy:
- Image = Class
- Container = Object
```

### Dockerfile
```
Instructions to build image

FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

---

## Docker Commands

### Image Commands
```bash
# Build image
docker build -t myapp:latest .

# List images
docker images

# Pull image
docker pull python:3.9

# Push image
docker push myapp:latest

# Remove image
docker rmi myapp:latest
```

### Container Commands
```bash
# Run container
docker run -d -p 8000:8000 myapp:latest

# Run interactive
docker run -it python:3.9 bash

# List running containers
docker ps

# List all containers
docker ps -a

# Stop container
docker stop <container_id>

# Remove container
docker rm <container_id>

# View logs
docker logs <container_id>

# Execute command in container
docker exec -it <container_id> bash
```

---

## Dockerfile Best Practices

### 1. Use Multi-Stage Builds
```dockerfile
# Build stage
FROM python:3.9 AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --user -r requirements.txt

# Runtime stage
FROM python:3.9-slim
WORKDIR /app
COPY --from=builder /root/.local /root/.local
COPY . .
ENV PATH=/root/.local/bin:$PATH
CMD ["python", "app.py"]
```

### 2. Minimize Layers
```dockerfile
# Bad
RUN apt-get update
RUN apt-get install -y curl
RUN apt-get clean

# Good
RUN apt-get update && \
    apt-get install -y curl && \
    apt-get clean
```

### 3. Use .dockerignore
```
.git
__pycache__
*.pyc
.env
venv/
node_modules/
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
      - db
      - redis
  
  db:
    image: postgres:14
    environment:
      POSTGRES_DB: myapp
      POSTGRES_USER: user
      POSTGRES_PASSWORD: password
    volumes:
      - postgres_data:/var/lib/postgresql/data
  
  redis:
    image: redis:7-alpine

volumes:
  postgres_data:
```

### Commands
```bash
# Start all services
docker-compose up -d

# Stop all services
docker-compose down

# View logs
docker-compose logs -f

# Scale service
docker-compose up -d --scale web=3
```

---

## Interview Questions

### Q1: Docker vs VM?
**Answer:** Docker containers share OS kernel (lightweight). VMs have full OS (heavy).

### Q2: What is Docker image layer?
**Answer:** Each instruction in Dockerfile creates a layer. Layers are cached and reusable.

### Q3: How to reduce Docker image size?
**Answer:** Use multi-stage builds, slim base images, .dockerignore, minimize layers.

### Q4: What is Docker volume?
**Answer:** Persistent storage for containers. Data survives container restarts.

### Q5: How to handle secrets in Docker?
**Answer:** Use Docker secrets, environment variables, or secret management tools.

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
```
