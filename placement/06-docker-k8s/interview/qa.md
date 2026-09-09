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

## Q21: What is Kubernetes Namespace and why use them?
A Namespace partitions a cluster into virtual sub-clusters for isolation and organization. Common namespaces: default, kube-system (control-plane components), kube-public, kube-node-lease. Resource quotas (ResourceQuota) and Limits can be applied per namespace. RBAC roles are namespace-scoped. Use namespaces for: environment separation (dev, staging, prod) within one cluster, team-based isolation, and rate limits. Don't overuse them — cross-namespace communication requires fully qualified DNS (service.namespace.svc) and NetworkPolicies.

```bash
# Common namespace operations
kubectl get namespaces
kubectl create namespace staging
kubectl config set-context --current --namespace=staging  # default ns for kubectl
kubectl get pods -n staging

# Resource quota per namespace
kubectl create quota staging-quota --hard=requests.cpu=4,requests.memory=8Gi \
  -n staging
```

## Q22: Explain the Kubernetes control plane components.
Control plane: **API server** (front door, validates and processes requests), **etcd** (distributed key-value store holding all cluster state), **scheduler** (assigns Pods to Nodes based on resources/affinity), **controller manager** (runs controllers: Deployments, ReplicaSets, endpoints), **cloud-controller-manager** (in managed clouds: load balancers, nodes API). Worker nodes run: **kubelet** (the agent that ensures containers are running, reports to API server), **kube-proxy** (implements Services via iptables/IPVS), and the **container runtime** (containerd/CRI-O). The scheduler only decides *which* node; kubelet does actual container start/stop.

## Q23: What is the difference between requests and limits — and how does the scheduler use them?
**requests** are the resources the scheduler *guarantees*: a Pod can only be scheduled to a Node with that much allocatable capacity. **limits** are a *ceiling*: the container can't use more (CPU is throttled; memory beyond the limit triggers OOMKilled). Setting requests without limits lets a container blow past its share and starve neighbors. Setting limits without requests makes the scheduler under-aware of true capacity utilization. Best practice: set both, with requests approximating observed steady-state usage and limits as 1.5-2x requests.

## Q24: What is a DaemonSet and when do you use it?
A DaemonSet ensures every (matching) Node runs exactly one copy of a Pod. New nodes get the Pod automatically; removed nodes drop it. Use for: log agents (Fluentd, Filebeat), metric agents (node-exporter, Datadog agent), kube-proxy replacement, storage drivers, and CNI plugins. DaemonSets are ideal for node-level infrastructure because they track node lifecycle automatically. Scaling doesn't apply (replicas = nodes); update with rollingUpdate strategy.

```yaml
apiVersion: apps/v1
kind: DaemonSet
metadata:
  name: node-exporter
spec:
  selector:
    matchLabels: {app: node-exporter}
  template:
    metadata:
      labels: {app: node-exporter}
    spec:
      tolerations:
        - key: node-role.kubernetes.io/control-plane
          operator: Exists
      containers:
        - name: node-exporter
          image: prom/node-exporter:v1.6.0
          ports: [{containerPort: 9100}]
```

## Q25: What is a Job and a CronJob in Kubernetes?
**Job** runs one or more Pods until a specified number successfully complete — for batch processing, migrations, and one-shot tasks. Job retries failed Pods (backoffLimit) automatically. **CronJob** runs Jobs on a schedule (standard cron syntax) — for nightly backups, report generation, data cleanup. Use `restartPolicy: OnFailure` or `Never` in Jobs (Pods in Jobs can't use Always). Set `ttlSecondsAfterFinished` (K8s 1.21+) to auto-clean finished Jobs.

```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: nightly-backup
spec:
  schedule: "0 2 * * *"   # 2am daily
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
            - name: backup
              image: backup-tool:1.0
              command: ["backup", "--to", "s3://bucket"]
      backoffLimit: 3
```

## Q26: What is a NetworkPolicy and how do you use it to lock down a cluster?
By default, all Pods can reach each other. A NetworkPolicy is a firewall at the Pod level — it selects Pods by labels and defines allowed ingress/egress. It requires a CNI that enforces policies (Calico, Cilium; Flannel does NOT support NetworkPolicies). Best practice: default-deny per namespace, then allow specific flows.

```yaml
# Default-deny all ingress in the namespace
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: default-deny-ingress
  namespace: api
spec:
  podSelector: {}
  policyTypes: [Ingress]

# Allow traffic from the web layer to the API layer
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-web-to-api
  namespace: api
spec:
  podSelector:
    matchLabels: {app: api}
  policyTypes: [Ingress]
  ingress:
    - from:
        - namespaceSelector:
            matchLabels: {tier: web}
```

## Q27: How do you do day-2 operations with kubectl — cordon, drain, taint?
Node maintenance workflow: (1) `kubectl cordon node` — mark unschedulable, no new Pods. (2) `kubectl drain node --ignore-daemonsets` — evict running Pods gracefully (respects PDBs). (3) Perform replacement work on the node (kernel patch, hardware swap). (4) `kubectl uncordon node` — resume scheduling. Applications automatically reschedule onto available nodes. Taints are markers that repel Pods; tolerations let specific Pods overcome them (e.g., GPU nodes have a gpu-only taint; model-serving Pods tolerate it).

```bash
# Full node maintenance cycle
kubectl cordon node-1
kubectl drain node-1 --ignore-daemonsets --delete-emptydir-data
# ...fix the node...
kubectl uncordon node-1

# Taint a node so only certain Pods run on it
kubectl taint nodes gpu-node-1 nvidia.com/gpu=present:NoSchedule
# Pod must tolerate: tolerations: [{key: nvidia.com/gpu, operator: Exists}]
```

## Q28: What is the difference between a Service, Endpoints, and EndpointSlices?
A Service just selects Pods via label selector. The **Endpoints** object (or EndpointSlices — an indexed, scalable evolution) is what actually holds the list of backing Pod IP:port pairs, maintained by the endpoints controller. When Pods come and go, Endpoints update — this is how kube-proxy knows where to forward traffic. For external backends or manually-managed endpoints, you can create a Service without a selector and define the Endpoints object yourself (e.g., pointing to an external database, or a manually managed legacy server).

```yaml
# Service with NO selector (manual endpoints)
apiVersion: v1
kind: Service
metadata:
  name: external-db
spec:
  ports: [{port: 5432, targetPort: 5432}]

---
apiVersion: v1
kind: Endpoints
metadata:
  name: external-db
subsets:
  - addresses: [{ip: 10.0.5.20}, {ip: 10.0.5.21}]
    ports: [{port: 5432}]
```

## Q29: How do you expose an app to the internet — NodePort, LoadBalancer, or Ingress?
**NodePort**: opens a static port on every node, routes to ClusterIP. Good for quick testing; security concern (any node IP works). **LoadBalancer**: provisions a cloud LB (ALB/NLB) that forwards to NodePorts — each Service costs money and gets an IP. **Ingress**: one external entry point (controller) routing by host/path to many Services — the production choice for HTTP(S). Use LoadBalancer directly for non-HTTP (gRPC, WebSockets via TCP/UDP) or when Ingress controller overhead isn't warranted. External + Ingress for HTTP; LoadBalancer for raw TCP/UDP; NodePort only for diagnosis/testing.

## Q30: How do you debug in Kubernetes — kubectl debug, ephemeral containers, and port-forward?
`kubectl debug` injects an ephemeral container or a copy of the Pod with a debug container (network, strace, tcpdump). It works for distroless images that lack a shell. `kubectl port-forward` tunnels local traffic to a Pod/Service (dev-time: access a DB Pod through a bastion service). For light debugging: `kubectl exec`, `kubectl logs -f`, `kubectl top`. Ephemeral containers (kubectl debug) share the Pod's namespaces, so you can debug a crash-looping container's neighbor without it running a shell.

```bash
# Port-forward to a database Pod
kubectl port-forward pod/postgres-0 5432:5432

# Debug a Pod using an ephemeral container
kubectl debug -it mypod --image=nicolaka/netshoot --target=main

# Debug a node (runs a privileged Pod on the node)
kubectl debug node/gke-node-1 -it --image=ubuntu

# Copy files out of a Pod
kubectl cp pod1:/etc/config.yaml ./config.yaml
```

## Q31: Helm vs Kustomize — which do you use?
**Helm**: the package manager — charts with templates, `values.yaml` per environment, versioned releases, rollback via Helm, dependency management (installing subcharts like Ingress-nginx), and sharing packages via repos (Artifact Hub). Downside: `helm template` semantics can hide what actually gets deployed; debugging rendered YAML requires `helm template --debug`. **Kustomize**: declarative config management built into kubectl — overlays (`base` + `overlays/prod`) patch existing YAML without templating. Use `kubectl apply -k overlays/prod`. Great when you already maintain plain manifests and want environment overlays without a template engine. In practice teams use both: Helm for third-party packages (prometheus, ingress-nginx, cert-manager), Kustomize (or Helm) for their own services. Kubectl natively supports Kustomize with `kubectl apply -k`.

```bash
# Template a chart to see what would be applied
helm template my-app ./chart -f values-prod.yaml

# Render and debug
helm get manifest my-app

# Kustomize: patch a values-like structure without templating
# base/kustomization.yaml
# apiVersion: kustomize.config.k8s.io/v1beta1
# kind: Kustomization
# resources: [deployment.yaml, service.yaml]
# overlays/prod/kustomization.yaml
#   resources: [../../base]
#   images: [{name: myapp, newTag: 1.2.0}]
```

---

## Q32: How do you roll back a bad release?
Kubernetes keeps rollout history per Deployment: `kubectl rollout history deployment/api`, then `kubectl rollout undo deployment/api` (or `--to-revision=2` for a specific revision). The Deployment controller reverts to the Pod template of the target revision — new ReplicaSet, ordered rollout, and old ReplicaSets are kept so you can flip back. This is why you must never delete old ReplicaSets manually or rely on `--record`. For Helm: `helm rollback my-app 2` restores the previous chart release and Pod template in one command.

```bash
# Deployment rollback
kubectl rollout status deployment/api
kubectl rollout history deployment/api
kubectl rollout undo deployment/api
kubectl rollout undo deployment/api --to-revision=3

# Helm rollback
helm history my-app
helm rollback my-app 2

# Pause/resume to verify before the rest of the pods change
kubectl rollout pause deployment/api
kubectl rollout resume deployment/api
```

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

**10. Using docker-compose in production beyond its limits**
```yaml
# WRONG: scaling out with compose needs shared state + restart discipline
version: "3.8"
services:
  api:
    build: .
    deploy:
      replicas: 3   # Compose scales, but with no self-healing/LB sharing
```

**11. Editing live containers instead of rebuilding images**
```bash
# WRONG: hotfix inside a running container — lost at next recreate
docker exec -it myapp sh -c "apt-get update && apt-get install -y curl"
docker commit myapp myapp:hotfix   # not reproducible

# RIGHT: rebuild from Dockerfile — reproducible, auditable
```

**12. Forgetting imagePullPolicy when using non-latest tags**
```yaml
# Default: ifNotPresent reuses cached images → stale deploys with the same tag
imagePullPolicy: Always   # or use unique immutable tags per build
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

## Summary

Docker/K8s interviews test layered understanding: image vs container, layers and caching, Dockerfile best practices (multi-stage, ordering, non-root), and Kubernetes primitives (Pod, Deployment, Service, Ingress, ConfigMap/Secret). The most commonly tested concepts are probes (liveness vs readiness), autoscaling (HPA), namespaces, DaemonSets, Jobs/CronJobs, NetworkPolicies, and day-2 node operations (cordon/drain/taint). Experienced candidates also know the control-plane components and how requests/limits affect scheduling.

## Key Takeaways

- Multi-stage builds reduce image size by separating build and runtime stages.
- Order Dockerfile instructions from least to most frequently changing for optimal caching.
- Liveness probe = restart container on failure; readiness probe = remove from Service endpoints.
- Requests guarantee scheduling; limits enforce caps; set both with limits ~1.5-2x requests.
- HPA scales on CPU/memory/custom metrics; combine with Cluster Autoscaler for node-level scaling.
- Node maintenance: cordon → drain → fix → uncordon; respect PodDisruptionBudgets.
- `kubectl debug` adds ephemeral containers to debug distroless or crash-looping Pods.
- NodePort per Service, LoadBalancer per non-HTTP Service, Ingress as the single HTTP(S) entry point.
- NetworkPolicies are the Pod-level firewall — default-deny then explicitly allow.
- Until HealthChecks/probes are configured, orchestration is flying blind.

---

## Next

- See [06-docker-k8s/practice/](../06-docker-k8s/practice/) for hands-on Docker and Kubernetes exercises
- Review [04-git-linux/interview/qa.md](../04-git-linux/interview/qa.md) for Git and Linux basics
- Review the cloud infrastructure book for advanced networking, security, and deployment patterns
