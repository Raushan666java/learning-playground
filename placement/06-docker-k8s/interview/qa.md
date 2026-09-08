# Docker, K8s & Cloud — Interview Q&A

## Q1: What's the difference between a Docker image and a container?
**A**: An image is a read-only template with the app code, dependencies, config, and filesystem layers -- like a class definition. A container is a running instance of an image with an added writable layer -- like an object. You can run multiple containers from the same image. Images are built from Dockerfiles and stored in registries (Docker Hub, ECR, GCR). Containers are ephemeral by default; data is lost when the container stops unless you use volumes.

## Q2: Explain Docker multi-stage builds.
**A**: Multi-stage builds use multiple FROM statements in one Dockerfile to separate build and runtime environments. Stage 1 compiles code with SDKs and build tools (large image). Stage 2 copies only the built artifact into a minimal base image (alpine, distroless). This reduces final image size dramatically: a Go binary might go from 1GB (build stage) to 10MB (runtime stage). Use --target to build only a specific stage: docker build --target runtime .

## Q3: What are Docker image layers and how does caching work?
**A**: Each Dockerfile instruction creates a read-only layer. Docker caches layers: if an instruction and its inputs haven't changed, Docker reuses the cached layer. Order Dockerfile instructions from least to most frequently changing: COPY requirements.txt before COPY . . so pip install is cached. Use docker history to inspect layers and their sizes. Layers are shared across images, saving disk space. The writable container layer sits on top of all image layers.

## Q4: What's the difference between CMD and ENTRYPOINT?
**A**: CMD provides default arguments that can be overridden at runtime: docker run myimage arg1 overrides CMD. ENTRYPOINT defines the executable that always runs: docker run myimage arg1 appends arg1 to ENTRYPOINT. Common pattern: ENTRYPOINT sets the command, CMD provides default args. Example: ENTRYPOINT ["python", "app.py"], CMD ["--port", "8000"]. Use exec form (JSON array) not shell form to avoid signal propagation issues.

## Q5: What's the difference between a Docker volume and a bind mount?
**A**: Volumes are managed by Docker, stored in /var/lib/docker/volumes/, and are portable across platforms. They persist data after containers stop and work well for databases. Bind mounts map a host directory directly into the container (docker run -v /host/path:/container/path). They are useful for development (live code reload) but depend on the host filesystem. Volumes are preferred for production; bind mounts for development.

## Q6: What are Docker network modes?
**A**: bridge (default): containers on a private virtual network, communicate via IP or DNS name. host: container shares the host's network stack directly (no isolation, highest performance). none: no networking. overlay: multi-host networking for Docker Swarm. macvlan: assigns a MAC address to the container, making it appear as a physical device. Use bridge for single-host, overlay for Swarm/multi-host, and host when network performance is critical.

## Q7: How does docker-compose work?
**A**: docker-compose.yml defines multi-container applications: services (containers), networks, and volumes. docker compose up starts all services, building images if needed. Key features: service dependencies (depends_on), environment variables, port mappings, volume mounts, and health checks. Compose creates a dedicated network for all services. Use profiles to start subsets. In production, consider Kubernetes for orchestration; Compose is best for local development and simple deployments.

## Q8: What is a Kubernetes Pod?
**A**: A Pod is the smallest deployable unit in K8s -- a group of one or more containers sharing the same network namespace (same IP, localhost communication), storage volumes, and lifecycle. Pods are ephemeral: they are created, destroyed, and never moved. A sidecar container pattern adds a helper (log collector, proxy) to the same Pod. Most Pods run a single container, but multi-container Pods are used for tightly coupled helpers.

## Q9: How does a Kubernetes Deployment work?
**A**: Deployment declaratively manages Pods and ReplicaSets. It specifies the desired state (replicas, container image, strategy) and the controller reconciles reality to match. Rolling updates create a new ReplicaSet with updated Pods while scaling down the old one (default strategy). Rollback with kubectl rollout undo. Configure maxSurge and maxUnavailable to control update speed. Use kubectl rollout status to monitor. Deployments handle self-healing: if a Pod crashes, the ReplicaSet replaces it.

## Q10: What's the difference between a Deployment and a StatefulSet?
**A**: Deployment: stateless apps, interchangeable Pods, fast scaling, rolling updates, no stable identity. StatefulSet: stateful apps (databases, Kafka) with stable network identities (pod-0, pod-1), stable persistent storage (PVC per Pod), ordered deployment/scaling (one at a time), and ordered termination (reverse order). Use StatefulSet when Pods need unique identities, persistent storage, or ordered startup/shutdown.

## Q11: What is a Kubernetes Service and what types exist?
**A**: A Service provides a stable IP and DNS name to access a set of Pods, abstracting Pod IP churn. It uses label selectors to find target Pods. Types: ClusterIP (default, internal only), NodePort (exposes on each node's IP at a static port), LoadBalancer (provisions a cloud load balancer for external access), ExternalName (CNAME alias to external DNS). For HTTP routing, use Ingress on top of a Service.

## Q12: Explain ConfigMaps and Secrets.
**A**: ConfigMap stores non-sensitive configuration as key-value pairs or config files. Secret stores sensitive data (passwords, tokens, TLS certs) with base64 encoding (not encryption by default) and optional encryption at rest. Both can be mounted as volumes or injected as environment variables in Pods. Update ConfigMaps/Secrets and restart Pods to pick up changes (or use rolling update). Prefer Secrets for anything sensitive, and enable etcd encryption in production.

## Q13: What is a Kubernetes Ingress?
**A**: Ingress provides HTTP/HTTPS routing to multiple Services under one external IP, with path-based routing (/api -> api-service, /web -> web-service), host-based virtual hosting, and TLS termination. It requires an Ingress Controller (nginx-ingress, traefik, ALB). Ingress rules define routing. For TCP/UDP or non-HTTP traffic, use a LoadBalancer Service or NodePort. For advanced routing (headers, canary), use Service Mesh (Istio) or Ingress annotations.

## Q14: What are liveness and readiness probes?
**A**: Liveness probe checks if a container is alive. If it fails, K8s restarts the container (handles deadlocks, infinite loops). Readiness probe checks if a container is ready to serve traffic. If it fails, the Pod is removed from Service endpoints (handles startup delays, temporary overload). Startup probe runs only at container startup, protecting slow-starting containers from premature liveness checks. Configure initialDelaySeconds, periodSeconds, and failureThreshold appropriately.

## Q15: What is HorizontalPodAutoscaler (HPA)?
**A**: HPA automatically scales the number of Pod replicas based on metrics: CPU utilization, memory usage, or custom metrics (requests per second, queue length). Configure target metrics (e.g., 70% CPU), min/max replicas, and a stabilization window. HPA polls metrics every 15 seconds (default). Scale-down is slower than scale-up to prevent thrashing. Combine with Cluster Autoscaler for node-level scaling. Use KEDA for event-driven autoscaling (Kafka, RabbitMQ).

## Q16: What is kubectl and its essential workflow?
**A**: kubectl is the CLI for interacting with the K8s API server. Essential commands: kubectl apply -f manifest.yaml (declarative apply), kubectl get pods/services/deployments (list resources), kubectl describe pod <name> (detailed info and events), kubectl logs <pod> (container logs), kubectl exec -it <pod> -- /bin/sh (shell into container), kubectl rollout status deployment/app (monitor updates), kubectl scale deployment app --replicas=3 (manual scaling), kubectl delete -f manifest.yaml (remove resources).

## Q17: What is Helm and why use it?
**A**: Helm is a package manager for Kubernetes. A Helm chart is a template-based package that bundles K8s manifests with configurable values. helm install myapp ./chart --set replicas=3 deploys a release. Helm enables: versioned deployments (helm upgrade/rollback), environment-specific configs (dev.yaml, prod.yaml), dependency management (charts depending on other charts), and reusable templates. Think of Helm as apt/yum for Kubernetes.

## Q18: What are container security best practices?
**A**: Run as non-root user (USER directive in Dockerfile, securityContext in K8s). Use minimal base images (alpine, distroless, scratch). Scan images for vulnerabilities with Trivy or Snyk. Never store secrets in images; use K8s Secrets or external vaults. Set read-only root filesystem (readOnlyRootFilesystem: true). Drop all capabilities and add only what's needed (drop: ALL, add: NET_BIND_SERVICE). Enable network policies. Use image pull policies: always or ifNotPresent (never use latest in production).

## Q19: How do you debug a crashing Pod in Kubernetes?
**A**: Start with: kubectl get pods (check status -- CrashLoopBackOff, ImagePullBackOff, OOMKilled). kubectl describe pod <name> (check Events for pull failures, scheduling issues, OOM). kubectl logs <name> --previous (get logs from the crashed container). Check resource limits: kubectl get pod -o yaml | grep -A5 resources. Verify config: kubectl get configmap/secret referenced by the Pod. For pending pods: check node capacity, resource requests, and node selectors. Use kubectl debug for ephemeral debug containers.

## Q20: What is the difference between docker save/load and docker export/import?
**A**: docker save/load works with images: docker save -o image.tar myimage:tag preserves layers and metadata. docker load -i image.tar loads it back. Use for transferring images between air-gapped machines. docker export/import works with containers: docker export <container> > container.tar exports the filesystem as a single flat tarball. docker import creates an image from that tar. export/import loses layers, history, and metadata; save/load preserves everything. For registries, use docker push/pull instead.

---

## Common Mistakes

**1. Using latest tag in production**
```dockerfile
# WRONG: unpredictable builds, no version pinning
FROM node:latest

# RIGHT: pin to a specific version
FROM node:20-alpine
```

**2. Running containers as root**
```dockerfile
# WRONG: container runs as root, security risk
CMD ["python", "app.py"]

# RIGHT: create and switch to non-root user
RUN adduser --disabled-password --gecos "" appuser
USER appuser
CMD ["python", "app.py"]
```

**3. Not using .dockerignore**
```bash
# WRONG: build context includes .git, node_modules, __pycache__
docker build .
# Sends 500MB+ context to daemon

# RIGHT: create .dockerignore
# .git
# node_modules
# __pycache__
# *.pyc
docker build .
```

**4. Busting the Docker cache with poor instruction ordering**
```dockerfile
# WRONG: COPY . . invalidates cache for pip install every time
COPY . .
RUN pip install -r requirements.txt

# RIGHT: copy dependency file first, then source
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
```

**5. Not setting resource limits in Kubernetes**
```yaml
# WRONG: container can consume all node resources
containers:
  - name: app
    image: myapp:1.0

# RIGHT: set resource requests and limits
containers:
  - name: app
    image: myapp:1.0
    resources:
      requests:
        cpu: "250m"
        memory: "128Mi"
      limits:
        cpu: "500m"
        memory: "256Mi"
```

**6. Using host network mode unnecessarily**
```bash
# WRONG: removes network isolation between containers
docker run --network host myapp

# RIGHT: use bridge (default) for isolation
docker run -p 8080:80 myapp
```

**7. Forgetting health checks in Docker**
```dockerfile
# WRONG: Docker has no way to know if the app is actually healthy
CMD ["python", "app.py"]

# RIGHT: add a health check
HEALTHCHECK --interval=30s --timeout=3s \
  CMD curl -f http://localhost:8000/health || exit 1
CMD ["python", "app.py"]
```

**8. Not using named volumes for persistent data**
```bash
# WRONG: anonymous volume is hard to manage and identify
docker run -v /var/lib/data myapp

# RIGHT: use named volumes for clarity and management
docker volume create app-data
docker run -v app-data:/var/lib/data myapp
```

**9. Exposing secrets as environment variables in plain text**
```yaml
# WRONG: secret visible in pod spec and kubectl describe
env:
  - name: DB_PASSWORD
    value: "supersecret"

# RIGHT: use K8s Secret reference
env:
  - name: DB_PASSWORD
    valueFrom:
      secretKeyRef:
        name: db-secret
        key: password
```

---

## Chapter Quiz (5 MCQ)

**Q1: What is the purpose of a Docker multi-stage build?**
- A) To run multiple containers simultaneously
- B) To separate build dependencies from runtime for smaller images
- C) To build images for multiple platforms
- D) To cache Docker layers across builds

**Answer: B**

**Q2: In Kubernetes, what happens when a Pod's liveness probe fails?**
- A) The Pod is removed from the Service
- B) K8s restarts the container
- C) The Pod is deleted permanently
- D) Nothing happens until the readiness probe also fails

**Answer: B**

**Q3: Which Docker command creates a persistent data store?**
- A) docker run -it myapp /bin/sh
- B) docker volume create mydata
- C) docker commit mycontainer myimage
- D) docker build -t myimage .

**Answer: B**

**Q4: What does a Kubernetes Deployment's rolling update do by default?**
- A) Stops all old Pods, then starts all new Pods
- B) Gradually replaces old Pods with new Pods, maintaining availability
- C) Creates a new Service for the updated Pods
- D) Backs up the old ReplicaSet before updating

**Answer: B**

**Q5: What is the difference between CMD and ENTRYPOINT in a Dockerfile?**
- A) CMD is required, ENTRYPOINT is optional
- B) ENTRYPOINT defines the executable; CMD provides default arguments that can be overridden
- C) CMD runs at build time; ENTRYPOINT runs at runtime
- D) They are interchangeable

**Answer: B**

---

## Next

- See [06-docker-k8s/practice/](../06-docker-k8s/practice/) for hands-on Docker and Kubernetes exercises
- Review [04-git-linux/interview/qa.md](../04-git-linux/interview/qa.md) for Git and Linux basics
- Review the cloud infrastructure book for advanced networking, security, and deployment patterns
