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

---

## Q16: CRDs vs Operators — what's the real difference?

A **Custom Resource Definition (CRD)** extends the Kubernetes API: you define a new resource type (e.g., `mongodb/instances.example.com`) whose schema the API server stores. On its own a CRD holds *data*, but nothing *acts* on it. An **Operator** is the controller that watches instances of the CRD and reconciles the cluster to match — it's the automation loop around CRDs. Core pattern: `controller-runtime`/Kubebuilder scaffolds generate the CRD + a reconciliation loop. Famous examples: Prometheus Operator (manages `Prometheus` CRD instances), MongoDB Operator, cert-manager (issues certificates), and Strimzi (manages Kafka). Interview answer: "an operator packages an application's knowledge (backup, upgrade, scaling quirks) into code that watches a CRD and makes the cluster converge to the desired state."

```yaml
# CRD defines the type
apiVersion: apiextensions.k8s.io/v1
kind: CustomResourceDefinition
metadata:
  name: mongodbs.db.example.com
spec:
  group: db.example.com
  versions: [{name: v1, served: true, storage: true}]
  scope: Namespaced
  names: {plural: mongodbs, singular: mongodb, kind: MongoDB}

# Operator then looks for MongoDB instances and creates
# StatefulSet + Service + PVC accordingly
apiVersion: db.example.com/v1
kind: MongoDB
metadata: {name: orders-db}
spec: {replicas: 3, storage: "100Gi", version: "7.0"}
```

---

## Q17: RBAC — how do you build least-privilege access?

RBAC has three building blocks. **Role/ClusterRole**: a set of permissions (`verbs` + `resources`), namespaced vs cluster-wide. **RoleBinding/ClusterRoleBinding**: binds a subject (User, ServiceAccount, Group) to a role. **ServiceAccount**: the identity a Pod uses when talking to the API server. Default ServiceAccounts have useless broad scrapings — create one per app, bind it to only what it needs. ServiceAccount-associated tokens (projected, short-lived) are what out-cluster tools (CI, ArgoCD) use today.

```yaml
kind: ClusterRole
apiVersion: rbac.authorization.k8s.io/v1
metadata: {name: metrics-reader}
rules:
  - apiGroups: [""]
    resources: ["pods", "services", "nodes"]
    verbs: ["get", "list", "watch"]
---
kind: ClusterRoleBinding
apiVersion: rbac.authorization.k8s.io/v1
metadata: {name: prometheus}
subjects: [{kind: ServiceAccount, name: prometheus, namespace: monitoring}]
roleRef: {kind: ClusterRole, name: metrics-reader, apiGroup: rbac.authorization.k8s.io}
```

---

## Q18: Service mesh — what problem does it solve and when do you pay the cost?

A service mesh (Istio, Linkerd, Consul) inserts a sidecar proxy into each Pod that intercepts east-west traffic. It gives: mTLS between Pods (encrypted + authenticated), fine-grained traffic routing (canary/weighted, request headers), retries/timeouts/circuit-breaking, distributed tracing (propagates trace headers), and observability (golden signals per service) — without application changes. Cost: an extra proxy hop per request (latency, though Linkerd ztunnel is vector-based and cheap), added resource usage, operational complexity, and debugging pain (extra hop hides in `tcpdump`). Interview verdict: adopt a mesh when you need org-wide mTLS, zero-trust policy, and complex canary routing at scale; for 10-20 services, Ingress + NetworkPolicy + good telemetry is usually enough.

---

## Q19: Ingress vs Gateway API — why is the industry moving?

Ingress is a single, best-effort resource: routing rules target Services with host/path; the actual features are implementation-specific annotations, and adding L7 features often means shimming (Service Mesh, external gateway controllers). The **Gateway API** (replacing Ingress since v1.24 beta/serving) splits concerns into three roles: **GatewayClass** (implementation), **Gateway** (infrastructure: listeners, ports, TLS), and **HTTPRoute** (app routing: matches, backends, filters, retries). It supports cross-namespace references, multiple traffic types (HTTP, TCP, and future), and in-mesh vs edge gateways with the same spec. Interview answer: "Gateway API decouples 'who owns infrastructure' from 'who owns routing' and gives the ecosystem one spec instead of per-controller annotations."

---

## Q20: Node affinity, taints, tolerations — how do you control placement?

Taints mark nodes to repel Pods; tolerations let specific Pods run anyway. NodeSelector is a brute-force label match; **nodeAffinity** adds soft (`preferred`) and hard (`required`) rules with operators (`In`, `NotIn`, `Exists`). Combined pattern for inference: GPU nodes tainted with `nvidia.com/gpu=present:NoSchedule`; the model-serving Deployment tolerates it + requires `nodeAffinity` label `gpu=yes`; CPU-only workloads have no toleration and stay on general node pools. That pins GPU Pods to GPU nodes while keeping general workloads off the expensive pool.

```yaml
affinity:
  nodeAffinity:
    requiredDuringSchedulingIgnoredDuringExecution:
      nodeSelectorTerms:
        - matchExpressions:
            - {key: gpu, operator: In, values: ["yes"]}
    preferredDuringSchedulingIgnoredDuringExecution:
      - weight: 100
        preference:
          matchExpressions:
            - {key: region, operator: In, values: ["ap-south-1"]}
tolerations:
  - {key: nvidia.com/gpu, operator: Exists, effect: NoSchedule}
```

---

## Q21: StatefulSets — why are they the right choice for databases, and their traps?

StatefulSet gives stable identity: Pod names `db-0`, `db-1`, stable DNS (`db-0.db-svc`), per-Pod PVCs bound in order, and ordered lifecycle (scale up 0→1→2, scale down 2→1→0, delete in reverse). That matches databases that need leader election and peer discovery. The traps: (1) deleting a StatefulSet does NOT delete its PVCs — you must delete them explicitly or the data survives/re-pins confusingly, (2) rolling updates are ordered and block on readiness, so a stalled replica stalls the whole rollout, (3) `headless service + peer discovery` setup is required for things like MongoDB/Cassandra clusters, (4) scale-down is destructive for data-bearing replicas unless your DB handles rebalancing. For most teams: use the DB's own operator (MongoDB Operator, Strimzi for Kafka, Zalando for Postgres) rather than raw StatefulSets.

---

## Q22: Pod security — how do you enforce it without breaking developers?

Pod Security Standards (replace deprecated PodSecurityPolicies) come as admission controllers with three levels: **privileged**, **baseline**, and **restricted**. Use a `PodSecurity` admission label per namespace: `pod-security.kubernetes.io/enforce: restricted` fails Pod creation that violates, `warn` / `audit` log violations. For fine-grained control, use OPA/Gatekeeper or Kyverno policies. Minimum baseline to declare in an interview: containers must not run as root, `privileged: false`, drop ALL capabilities, `readOnlyRootFilesystem: true`, seccomp/apparmor profiles, and `runAsNonRoot: true`.

```yaml
# Namespace that rejects privileged Pods
metadata:
  name: api
  labels:
    pod-security.kubernetes.io/enforce: baseline
    pod-security.kubernetes.io/warn: restricted

# A restricted-compliant container securityContext
securityContext:
  runAsNonRoot: true
  runAsUser: 10001
  allowPrivilegeEscalation: false
  capabilities: {drop: ["ALL"]}
  seccompProfile: {type: RuntimeDefault}
  readOnlyRootFilesystem: true
```

---

## Q23: LimitRange vs ResourceQuota vs requests/limits — who does what?

Requests/limits live on the container: how *this* pod behaves. **LimitRange** applies defaults and constraints to a namespace: it sets default requests/limits for containers that omit them and caps min/max per container — catching the person who forgets. **ResourceQuota** caps the *aggregate* of the namespace: total CPU/memory across all containers, count of PVCs, count of Services, etc., used for per-team fairness in shared clusters. Chain: container (requests/limits) → LimitRange (namespace defaults & single-container bounds) → ResourceQuota (namespace totals) → node allocatable capacity.

```yaml
apiVersion: v1
kind: LimitRange
metadata: {name: default-limits, namespace: api}
spec:
  limits:
    - default: {cpu: "500m", memory: "256Mi"}      # applied when omitted
      defaultRequest: {cpu: "100m", memory: "64Mi"}
      type: Container
---
apiVersion: v1
kind: ResourceQuota
metadata: {name: api-ns-quota, namespace: api}
spec:
  hard:
    requests.cpu: "4"
    requests.memory: 8Gi
    limits.cpu: "8"
    limits.memory: 16Gi
    persistentvolumeclaims: "20"
```

---

## Q24: GPU nodes and spot instances — the AI engineering specifics

GPU scheduling: request the device as a resource — `nvidia.com/gpu: "1"` — via the NVIDIA device plugin (DaemonSet installed on GPU nodes); requests must equal limits (you can't oversubscribe a GPU). GPUs are not fungible: pin by model (A100 vs T4 affects batch utility), and use node pools per GPU type. Spot instances: 60-80% cheaper but reclaimable with 2-minute notice — acceptable for training (checkpoint + resume) and stateless inference workers; unacceptable for stateful stores or leader election. **Pre-flight checks**: auto-checkpoint training every N steps to a cheap/durable place (S3 with checkpointing libs like `torch.distributed.checkpoint`), design inference so replicas are interchangeable, and never put a single-raft-leader Pod solely on spot nodes.

```yaml
resources:
  requests:
    nvidia.com/gpu: "1"     # == limits; cannot request 0.5 GPU
  limits:
    nvidia.com/gpu: "1"
```

---

## Common Mistakes

**1. Assuming Kubernetes solves all deployment problems**
K8s adds operational complexity. For small teams (<5 engineers) or simple apps (monolith, single service), a managed service (Cloud Run, ECS Fargate, App Service) is simpler and cheaper. Adopt K8s when you genuinely need multi-service orchestration, auto-scaling, or multi-cloud portability.

**2. Over-provisioning resource requests**
Setting CPU/memory requests too high wastes cluster capacity (nodes can't schedule other Pods). Setting too low causes OOMKills and CPU throttling. Profile actual usage with `kubectl top pods` and set requests at the 75th percentile of observed usage.

**3. Not using readiness probes for slow-starting apps**
Without a readiness probe, K8s sends traffic to a Pod before the app has finished initializing (database migrations, cache warming). The result: 500 errors for the first 30 seconds after deployment. Always add a readiness probe that checks a real endpoint.

**4. Hardcoding environment-specific values in manifests**
```yaml
# WRONG: URL baked into the manifest
env:
  - name: DATABASE_URL
    value: "postgres://prod-server:5432/mydb"

# RIGHT: use ConfigMaps/Secrets per environment
env:
  - name: DATABASE_URL
    valueFrom:
      secretKeyRef:
        name: db-url
        key: url
```

**5. Ignoring Pod Disruption Budgets**
Without a PDB, cluster upgrades or node drains can evict all replicas of a critical service simultaneously, causing downtime. Define a PDB to guarantee minimum available replicas during voluntary disruptions:
```yaml
apiVersion: policy/v1
kind: PodDisruptionBudget
metadata:
  name: api-pdb
spec:
  minAvailable: 2
  selector:
    matchLabels:
      app: api
```

---

## Chapter Quiz (5 MCQ)

**Q1: What QoS class is assigned when requests equal limits?**
- A) BestEffort
- B) Burstable
- C) Guaranteed
- D) Premium

**Answer: C**

**Q2: Which Ingress controller supports canary deployments via annotations?**
- A) nginx-ingress
- B) traefik
- C) Both via different annotation styles
- D) Neither

**Answer: C**

**Q3: What does `kubectl rollout undo` do?**
- A) Deletes the Deployment
- B) Reverts to the previous ReplicaSet revision
- C) Pauses all Pods
- D) Resets the Service

**Answer: B**

**Q4: A Pod in CrashLoopBackOff with OOMKilled in events means:**
- A) The image doesn't exist
- B) The container exceeded its memory limit
- C) The node is out of disk
- D) The liveness probe is failing

**Answer: B**

**Q5: Which access mode supports multiple nodes reading and writing simultaneously?**
- A) ReadWriteOnce
- B) ReadOnlyMany
- C) ReadWriteMany
- D) ReadWriteOncePod

**Answer: C**

---

## Summary

Deep K8s interviews focus on operational concerns: resource management (requests/limits/QoS), storage (PV/PVC/StorageClass), networking (Pod IPs, Services, Network Policies), and debugging (CrashLoopBackOff, OOMKilled, Pending). The most valuable skill is systematic debugging: kubectl get → describe → logs → exec → top.

## Key Takeaways

- Resource requests guarantee scheduling; limits enforce caps. Set both for every container.
- GPU resources must have requests equal to limits (you cannot fractionalize a GPU).
- Pod Disruption Budgets prevent voluntary disruptions from taking down all replicas.
- CrashLoopBackOff = check logs; OOMKilled = increase memory limit; ImagePullBackOff = verify image name/tag.
- Helm templates K8s manifests with variables; one chart, multiple values files for environments.
- ArgoCD implements GitOps: it watches a git repo and auto-syncs cluster state.
- Readiness probes must check a real endpoint, not just "process is running."

---

## Next

- See [06-docker-k8s/practice/](../06-docker-k8s/practice/) for hands-on Docker and Kubernetes exercises
- Review [cloud-qa.md](cloud-qa.md) for AWS/Azure/GCP cloud interview Q&A
- Review the cloud infrastructure book for advanced networking, security, and deployment patterns
