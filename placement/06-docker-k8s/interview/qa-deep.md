# Docker & Kubernetes Interview Q&A — Deep Dive

> 15 questions with 300-word answers, tradeoffs, and real-world examples.
> Target: Backend/AI-ML engineer interviews at 10-12 LPA.

---

## Q1: What is Docker and how does it differ from virtual machines?

Docker containers share the host OS kernel. VMs run a full guest OS. This is the fundamental difference.

**Container vs VM architecture:**
```
VM:  Hardware -> Hypervisor -> Guest OS -> App
Containers: Hardware -> Host OS -> Container Engine -> Apps (shared kernel)
```

**Why containers are lighter:**
- No guest OS = smaller image (10MB vs 1GB)
- Start in milliseconds (not minutes)
- Share kernel = less memory overhead
- Higher density: run 100 containers where you'd run 5 VMs

**When to use VMs:** Running different OS, strong isolation required, non-Linux workloads.
**When to use containers:** Microservices, CI/CD, development environments, AI/ML GPU passthrough.

**Real example:** A team of 10 developers. Without containers: "works on my machine" bugs. With Docker: `docker-compose up` gives everyone identical environment. Deploy same container to production.

---

## Q2: Explain the Dockerfile best practices for efficient images.

A Dockerfile is a recipe for building a Docker image. Each instruction creates a layer. Layers are cached and reused.

**Best practices:**

**1. Multi-stage builds:**
```dockerfile
FROM python:3.11 AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --user -r requirements.txt

FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /root/.local /root/.local
COPY . .
CMD ["python", "main.py"]
```
Build dependencies (gcc, make) aren't in final image. Reduces image from 1GB to 100MB.

**2. Order instructions from least to most frequently changing:**
```dockerfile
# GOOD: dependencies cached separately
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
```

**3. Use .dockerignore:** Exclude `.git`, `__pycache__`, `.env`, `node_modules`.

**4. Pin base image versions:** `FROM python:3.11.4-slim` not `FROM python:latest`.

**5. Don't run as root:** `RUN adduser --disabled-password appuser && USER appuser`.

---

## Q3: What is docker-compose and when would you use it?

docker-compose defines and runs multi-container apps with a single YAML file.

```yaml
version: "3.8"
services:
  api:
    build: .
    ports: ["8000:8000"]
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/mydb
    depends_on: [db, redis]
  db:
    image: postgres:15
    volumes: [pgdata:/var/lib/postgresql/data]
  redis:
    image: redis:7-alpine
volumes:
  pgdata:
```

**When to use:** Local development, integration testing, demo environments.
**When NOT to use:** Production (use Kubernetes), multi-machine deployments.

---

## Q4: What is Kubernetes and why do you need it?

Kubernetes (K8s) is a container orchestration platform. Docker runs one container on one machine. K8s runs thousands of containers across hundreds of machines.

**What K8s provides:** Auto-scaling, self-healing, load balancing, rolling updates, service discovery, secret management.

**When you need K8s:** 10+ microservices, multiple environments, auto-scaling, zero-downtime deployments, 5+ engineers.
**When you DON'T:** Single monolith, small team, simple deployment, budget constraints ($500+/month minimum).

---

## Q5: Explain Pod, Deployment, Service, Ingress.

**Pod:** Smallest deployable unit. Contains 1-2 containers sharing network/storage.
**Deployment:** Manages pod replicas, handles rolling updates and rollbacks.
**Service:** Stable network endpoint for pods (pods are ephemeral). Types: ClusterIP (internal), NodePort, LoadBalancer.
**Ingress:** HTTP routing layer. Routes external traffic to services based on hostname/path.

---

## Q6: How do you handle secrets in Kubernetes?

Kubernetes Secrets are base64-encoded (NOT encrypted). For production: use External Secrets Operator (syncs from AWS Secrets Manager), Sealed Secrets (git-safe), or HashiCorp Vault.

Best practices: Never commit secrets to git, use RBAC to restrict access, rotate periodically, separate secrets per environment.

---

## Q7: How do you debug a failing pod?

```bash
kubectl get pods                              # Check status
kubectl describe pod <pod-name>               # Events and state
kubectl logs <pod-name> --previous            # Logs from crashed container
kubectl exec -it <pod-name> -- /bin/bash      # Shell into pod
kubectl top pods                              # Resource usage
```

Common failures: CrashLoopBackOff (check logs), ImagePullBackOff (check image name), Pending (insufficient resources), OOMKilled (increase memory limit).

---

## Q8: How do you do rolling updates and rollbacks?

**Rolling update:** Create new pod, wait for ready, terminate old pod. Repeat. Zero downtime.
**Rollback:** `kubectl rollout undo deployment/my-app`
**Canary:** Deploy new version to 1 pod, route 25% traffic via service labels.
**Blue-green:** Deploy v2 as separate deployment, switch service selector instantly.

---

## Q9: How do you configure resource limits?

```yaml
resources:
  requests:    # guaranteed minimum
    memory: "256Mi"
    cpu: "250m"
  limits:      # maximum allowed
    memory: "512Mi"
    cpu: "1000m"
```

QoS classes: Guaranteed (requests=limits, highest priority), Burstable (requests<limits), BestEffort (no limits, first evicted).

For AI/ML: GPU must be request=limit (`nvidia.com/gpu: "1"`).

---

## Q10: ConfigMaps vs Secrets?

ConfigMaps: non-sensitive config (URLs, feature flags). Secrets: sensitive data (passwords, API keys). Both can be mounted as env vars or files. Secrets are (optionally) encrypted at rest.

---

## Q11: How does Kubernetes networking work?

Every pod gets its own IP. Pods communicate directly without NAT. Services provide stable IPs. DNS resolves service names. Network Policies act as firewalls. CNI plugins (Calico, Flannel, Cilium) handle underlying networking.

---

## Q12: How do you monitor a Kubernetes cluster?

Three pillars: Metrics (Prometheus + Grafana), Logs (Loki or ELK), Traces (Jaeger or Tempo). Key metrics: pod restart count, request rate, error rate, latency (p50/p95/p99), CPU/memory usage.

---

## Q13: How do you manage persistent storage?

PersistentVolumeClaim (PVC) requests storage. PersistentVolume (PV) provides it. StorageClass defines provisioner (AWS EBS, GCP PD). Access modes: ReadWriteOnce (single node), ReadWriteMany (NFS/EFS). Use StatefulSet for databases.

---

## Q14: What is Helm?

Helm is a package manager for K8s. It templates K8s manifests with variables. One chart + one values file per environment. `helm install my-app ./chart -f values-prod.yaml`. Charts are reusable and shareable.

---

## Q15: How do you do CI/CD with Kubernetes?

Pipeline: Code commit -> Build Docker image -> Push to registry -> Update K8s manifest -> `kubectl apply`. Tools: GitHub Actions, GitLab CI, ArgoCD (GitOps). ArgoCD watches git repo, auto-syncs to cluster. Canary deployments with Argo Rollouts.

