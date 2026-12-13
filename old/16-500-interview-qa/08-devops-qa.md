# DevOps Interview Q&A (36 Questions)

---

## CI/CD (6 Questions)

### Q1: What are the typical stages of a CI/CD pipeline?
**Answer:**
- Build: compile code, install dependencies, produce artifacts (Docker images, binaries, packages)
- Test: unit tests, integration tests, linting, type checking, static analysis, security scanning (SAST)
- Package: containerize the application, tag the image with a commit SHA or semantic version, push to a registry
- Deploy: push artifact to staging environment, run smoke tests, run end-to-end tests, promote to production after approval
- Monitor: post-deploy health checks, error rate monitoring, latency tracking, alerting on anomalies
- A good pipeline fails fast: run the quickest checks (lint, unit tests) before expensive ones (integration tests, container builds)
- Pipeline as code: define the entire pipeline in a version-controlled file (Jenkinsfile, .github/workflows, .gitlab-ci.yml)
- Parallelize independent stages (lint and test can run simultaneously) to reduce total pipeline time

### Q2: Compare GitHub Actions vs Jenkins for CI/CD.
**Answer:**
- GitHub Actions: hosted CI/CD platform integrated with GitHub repos; YAML-based workflow definitions; free for public repos; limited to 2000 minutes/month on free tier
- Jenkins: self-hosted, open-source automation server; plugin-based architecture with 1800+ plugins; extremely flexible; requires server maintenance, Java runtime, and security patching
- GitHub Actions is simpler to set up: define a workflow YAML in .github/workflows and it runs on push, pull request, or schedule
- Jenkins excels in complex enterprise pipelines with custom plugins, private infrastructure requirements, and strict compliance (air-gapped environments)
- GitHub Actions can use self-hosted runners for larger builds or specific hardware (GPU runners for ML)
- Jenkins scales by adding agent nodes; GitHub Actions scales by using more concurrent jobs or self-hosted runners
- Consider: GitHub Actions locks you into the GitHub ecosystem; Jenkins works with any Git provider

### Q3: What are build artifacts and how should they be managed?
**Answer:**
- Build artifacts are the output of a build stage: compiled binaries, Docker images, Python wheels, JavaScript bundles, JAR files, Helm charts
- Artifacts should be immutable: once built, the exact same artifact is promoted through staging and production without rebuilding
- Use a centralized artifact repository: Docker Hub or ECR for container images, Nexus or Artifactory for generic binaries, PyPI (or private PyPI) for Python packages, npm registry for Node.js packages
- Tag artifacts with commit SHA, semantic version, or build number; never use the `latest` tag in production deployments
- Retain artifacts for audit trails and rollbacks, but enforce a retention policy to control storage costs (e.g. keep last 30 days of nightly builds, keep all release versions)
- Sign artifacts for supply chain security: Docker image signing with cosign, package signing with GPG or Sigstore
- Store build metadata alongside artifacts: which commit, which branch, who triggered the build, what tests passed

### Q4: What is environment promotion and how do you implement it?
**Answer:**
- Promotion is the process of moving an artifact through environments in order: development -> staging -> production
- The same artifact that passes staging tests is deployed to production; do not rebuild for production; rebuilds introduce inconsistency
- Use approval gates between environments: auto-approval for dev (every merge to main), manual approval for production (human review or change advisory board)
- Feature flags (LaunchDarkly, Unleash, Flagsmith) allow deploying code to production without enabling it for all users; enables trunk-based development
- Canary deployments promote to a small percentage of production traffic first; gradually increase if metrics look healthy
- Blue-green deployments maintain two identical environments; promote by switching the load balancer from blue to green; instant rollback by switching back
- Track promotion status: which artifact is in which environment; dashboards showing deployment state across environments

### Q5: What are common rollback strategies?
**Answer:**
- Blue-green: keep the previous version running on the old environment; switch traffic back to it instantly if the new version fails; simplest and fastest rollback
- Canary: gradually route traffic to the new version (1%, 5%, 25%, 100%); roll back by shifting traffic back to the old version at any point; requires traffic splitting infrastructure
- Rolling update: replace instances one at a time with the new version; roll back by re-deploying the previous version; Kubernetes handles this natively with rollout undo
- Kubernetes rollback: kubectl rollout undo deployment/<name> reverts to the previous revision; kubectl rollout history deployment/<name> shows all revisions
- Database migrations are the hardest part of rollback: design backward-compatible migrations that work with both old and new code; avoid destructive migrations in the same deployment as code changes
- Feature flag rollback: disable the feature flag without redeploying; instant rollback for feature-gated changes
- Automated rollback: configure health check gates during deployment; if the new version fails health checks for N consecutive checks, automatically trigger rollback

### Q6: What is trunk-based development and how does it affect CI/CD?
**Answer:**
- Developers merge small, frequent commits (a few times per day) to a single branch (main or master) rather than maintaining long-lived feature branches
- Feature flags replace feature branches for incomplete work: code is deployed to production behind a flag, enabled gradually
- CI/CD runs on every merge to main; deployment to production is immediate or gated by a feature flag and automated checks
- Reduces merge conflicts because branches are short-lived; simplifies the branching model (no gitflow, no develop branch)
- Requires strong automated testing: if every merge goes to production, the test suite must be reliable and fast (target < 10 minutes for the full pipeline)
- Pull requests are small and reviewed quickly; large features are broken into vertical slices that can be merged independently
- Trunk-based development is a prerequisite for continuous deployment: you cannot deploy continuously if features live on branches for weeks

---

## Docker (7 Questions)

### Q7: What is the difference between a Docker image and a container?
**Answer:**
- Image: an immutable, read-only template containing the application code, runtime, libraries, filesystem layers, environment variables, and default command; built from a Dockerfile
- Container: a running instance of an image; it adds a writable layer on top for runtime data (logs, temp files, user uploads); containers are isolated from each other and the host
- One image can produce many containers; containers are ephemeral by default (data is lost when the container is removed unless stored in a volume)
- Images are built via docker build; containers are created and started via docker run or docker compose up
- Images are stored in registries (Docker Hub, ECR, GCR, ACR); containers run on Docker hosts (your laptop, EC2 instance, Kubernetes node)
- Images are versioned with tags (myapp:1.2.3) or digests (myapp@sha256:abc123...); tags can be overwritten, digests are immutable
- Inspect image layers with docker history <image> to see what each Dockerfile instruction added

### Q8: What are Dockerfile best practices for production images?
**Answer:**
- Use a minimal base image: python:3.12-slim, node:20-alpine, or gcr.io/distroless/static for compiled binaries; avoid full ubuntu or debian unless you need their tools
- Order Dockerfile instructions from least to most frequently changing to maximize layer caching: install system dependencies first, then copy requirements.txt, install Python/Node dependencies, then copy application code
- Combine RUN commands with && to reduce the number of layers; clean up package manager caches in the same RUN layer (rm -rf /var/cache/apk/* for Alpine)
- Use a non-root USER for security: add a dedicated user (adduser --disabled-password --no-create-home appuser) and switch to it with USER before CMD
- Use .dockerignore to exclude node_modules, .git, tests, __pycache__, .env files, and other unnecessary files from the build context
- Pin base image versions with a SHA256 digest for reproducible builds: FROM python:3.12-slim@sha256:abc123...
- Use LABEL instructions for metadata: maintainer, version, description; helps with image management in registries

### Q9: What are multi-stage builds and why use them?
**Answer:**
- Multi-stage builds use multiple FROM statements in a single Dockerfile; each FROM starts a new build stage; artifacts from one stage can be copied to a later stage using the COPY --from directive
- The final image only contains the runtime and compiled artifacts, not build tools, source code, or intermediate build files
- Example for Go: build the binary in golang:1.22 image (800MB), copy only the binary to scratch image (5MB); final image is 85x smaller
- Example for Python: install build dependencies in a builder stage, compile wheels, copy only the wheels and runtime dependencies to a slim stage
- Reduces final image size dramatically: a Node.js app build might go from 900MB (with node_modules and devDependencies) to 120MB (production only)
- Keeps build dependencies separate from runtime dependencies for better security: no gcc, make, or dev headers in the production image
- Named stages make COPY --from more readable: FROM builder AS buildstage; COPY --from=buildstage /app/dist /app/dist

### Q10: What is the difference between a Docker volume and a bind mount?
**Answer:**
- Volume: managed by Docker; stored in a Docker-managed directory (/var/lib/docker/volumes/); portable across Docker hosts; created via docker volume create or the volumes: directive in docker-compose.yml
- Bind mount: maps a specific host path to a container path (/host/path:/container/path); host file changes are reflected in the container immediately; depends on the host filesystem structure
- Volumes are preferred for persistence in production: database data, uploaded files, application state; they survive container restarts and removal
- Bind mounts are useful for development: mount your source code into the container for live reload; edit files on your host, see changes in the container instantly
- Volumes support drivers for cloud storage (EFS, S3, NFS); bind mounts are limited to the local filesystem
- Named volumes are best for production: docker volume create mydata; anonymous volumes are harder to identify and manage
- Read-only bind mounts: mount as :ro to prevent the container from modifying host files (mount config files as read-only)

### Q11: How do Docker networks work?
**Answer:**
- Bridge (default): containers on the same bridge network can communicate via container name or IP address; each container gets its own network namespace connected through a virtual bridge
- Host: the container shares the host's network namespace directly; no network isolation but maximum performance; the container uses the host's IP and ports
- None: no networking; the container is completely isolated; useful for batch jobs that do not need network access
- Overlay: spans multiple Docker hosts; used in Docker Swarm for multi-host container networking; creates a distributed bridge across nodes
- Macvlan: assigns a MAC address to the container, making it appear as a physical device on the network; useful for legacy applications that expect to be directly on the LAN
- Containers resolve each other by name using Docker's embedded DNS server (127.0.0.11) on user-defined bridge networks; the default bridge does not support name resolution
- Create custom bridge networks for application stacks: docker network create myapp; all services in the same stack communicate via container names

### Q12: What is Docker Compose and when would you use it?
**Answer:**
- Docker Compose defines multi-container applications in a YAML file (docker-compose.yml or compose.yaml)
- Each service (app, database, cache, queue, reverse proxy) is defined with its image or build context, ports, volumes, environment variables, dependencies, and network connections
- docker compose up starts all services in the defined order; docker compose down stops and removes them; docker compose logs shows combined logs
- Useful for local development: spin up the full application stack (app + PostgreSQL + Redis + RabbitMQ) with one command
- Compose profiles let you start subsets of services: docker compose --profile dev up starts only services tagged with the dev profile
- Compose is not a replacement for Kubernetes in production; it is designed for single-host, development, and testing scenarios
- Compose supports build context: define Dockerfile build options directly in the YAML; docker compose build builds all services

### Q13: How do you debug a failing Docker container?
**Answer:**
- Check logs: docker logs <container> shows stdout/stderr; docker logs --tail 100 -f <container> for streaming recent logs
- docker compose logs <service> shows logs for a specific service in a Compose stack; docker compose logs --follow for real-time streaming
- Inspect container state: docker inspect <container> shows environment variables, mounts, network settings, state, and restart count
- Exec into a running container: docker exec -it <container> /bin/sh (or /bin/bash) to explore the filesystem, check config, verify environment variables
- Check exit code: 0 = normal exit, 1 = general application error, 126 = permission denied (not executable), 127 = command not found, 137 = OOM killed (SIGKILL), 139 = segmentation fault (SIGSEGV), 143 = terminated (SIGTERM)
- Build debugging: docker build --progress=plain --no-cache shows full output for each Dockerfile instruction
- Use docker system df to check disk usage if the issue is storage-related; docker system prune to clean up unused images, containers, and networks

---

## Kubernetes (8 Questions)

### Q14: What are Pods, Deployments, and Services in Kubernetes?
**Answer:**
- Pod: the smallest deployable unit in Kubernetes; one or more co-located containers that share network namespace (same IP address, localhost communication) and storage volumes
- Deployment: a declarative resource that manages ReplicaSets and Pods; handles rolling updates, rollbacks, replica scaling, and desired state reconciliation
- Service: a stable network abstraction (ClusterIP for internal access, NodePort for direct node access, LoadBalancer for cloud load balancer) that routes traffic to a set of Pods selected by labels
- A Deployment creates a ReplicaSet which creates Pods; the Deployment controller manages the ReplicaSet during updates
- A Service uses label selectors to find target Pods; when Pods are created or destroyed during rolling updates, the Service automatically updates its endpoint list
- In production, always use Deployments instead of bare Pods; the Deployment controller automatically replaces failed Pods, maintains the desired replica count, and manages updates
- StatefulSet is the alternative to Deployment for stateful workloads that need stable network identities and persistent storage

### Q15: What are liveness, readiness, and startup probes?
**Answer:**
- Liveness probe: checks if the container is alive and healthy; if the probe fails past the failureThreshold, Kubernetes restarts the container; use for detecting deadlocks, infinite loops, and crashed processes
- Readiness probe: checks if the container is ready to receive traffic; if the probe fails, the Pod is removed from the Service's endpoint list; traffic stops flowing to the Pod but it is not restarted
- Startup probe: runs once when the container starts; disables liveness and readiness probes until it succeeds; essential for slow-starting applications (Java apps with large heaps, ML model loading)
- Configure probe parameters: initialDelaySeconds (wait before first probe), periodSeconds (probe interval), timeoutSeconds (probe response deadline), failureThreshold (consecutive failures before action), successThreshold (consecutive successes to be considered healthy)
- Use HTTP GET probes for web services (check /health endpoint), TCP socket probes for non-HTTP services, and exec probes for custom health check scripts
- Common mistake: setting liveness probe too aggressively causes restart loops for applications under high load; start with generous timeouts and tighten based on observed behavior
- Startup probe should have a large failureThreshold (e.g. 30) and short periodSeconds (e.g. 10) to allow up to 5 minutes for startup

### Q16: What are ConfigMaps and Secrets in Kubernetes?
**Answer:**
- ConfigMap: stores non-sensitive configuration data as key-value pairs or entire config files; mounted into Pods as environment variables or files via volumes
- Secret: stores sensitive data (passwords, API keys, tokens, TLS certificates); base64-encoded by default (not encrypted); mounted into Pods the same way as ConfigMaps
- Both are namespace-scoped: a ConfigMap or Secret in namespace A is not accessible from namespace B by default
- Mount as files: use a volume mount; the Pod sees the config as files in a directory; updates to the ConfigMap/Secret eventually propagate to the mounted files (with a delay)
- Mount as env vars: use configMapRef or secretRef in the Pod spec; changes to the ConfigMap/Secret do not automatically update env vars in running Pods (requires restart)
- Secrets should be encrypted at rest: enable encryption provider configuration in etcd, or use external secrets managers (AWS Secrets Manager, HashiCorp Vault) with the External Secrets Operator
- Use immutable ConfigMaps and Secrets for critical configuration: set immutable: true to prevent accidental changes that could cause Pod restarts across the cluster

### Q17: How does the Horizontal Pod Autoscaler (HPA) work?
**Answer:**
- HPA monitors metrics and automatically adjusts the number of Pod replicas in a Deployment or ReplicaSet
- Default behavior: target 80% CPU utilization across all Pods; if average CPU exceeds target, HPA scales up; if below, HPA scales down
- HPA queries metrics from the metrics server (built-in CPU/memory) or a custom metrics API adapter (Prometheus, Datadog, KEDA)
- Scale-up is faster than scale-down: HPA adds Pods quickly during traffic spikes but uses a stabilization window (default 5 minutes) before scaling down to prevent flapping
- Custom metrics: configure HPA to scale on requests-per-second, queue depth, or any Prometheus metric using the Prometheus adapter or KEDA
- HPA does not work well with StatefulSets or DaemonSets; use manual scaling or KEDA for stateful workloads
- Set resource requests and limits on Pods; HPA calculates utilization as (current resource usage / resource request); inaccurate requests lead to incorrect scaling decisions
- Advanced: use multi-metric HPA (scale based on both CPU and memory) and behavioral configuration (scale-up/down policies, stabilization windows)

### Q18: What are Kubernetes namespaces and when should you use them?
**Answer:**
- Namespaces partition a single Kubernetes cluster into virtual clusters; they provide scope for names (two Pods can have the same name in different namespaces) and access control
- Default namespaces: default (user workloads), kube-system (cluster components like CoreDNS, kube-proxy), kube-public (cluster information, readable by all)
- Create custom namespaces for: team separation (team-a, team-b), environment isolation (dev, staging, production), multi-tenancy (customer-a, customer-b)
- ResourceQuotas per namespace: limit total CPU, memory, and object counts (e.g. max 10 Pods, max 4GB memory per namespace)
- LimitRanges per namespace: set default and maximum resource requests and limits for individual Pods and containers
- NetworkPolicies can restrict cross-namespace traffic: allow traffic from namespace A to namespace B only on specific ports
- Use namespaces for logical separation; use separate clusters for strict isolation (compliance, security boundaries, different Kubernetes versions)

### Q19: What is the difference between an Ingress and a NodePort Service?
**Answer:**
- NodePort: exposes a Service on a static port (range 30000-32767) on every node in the cluster; direct access via nodeIP:nodePort; simple but not production-grade (no path routing, no TLS termination, port management)
- Ingress: an API object that manages external HTTP/HTTPS routing to Services based on rules (path-based, host-based); requires an Ingress Controller (NGINX Ingress, Traefik, AWS Load Balancer Controller)
- Ingress supports: path-based routing (/api -> api-service, /web -> frontend-service), host-based routing (api.example.com, web.example.com), TLS termination with cert-manager for automatic certificate management, rate limiting, CORS configuration via annotations
- NodePort is useful for development and testing; Ingress is the standard for production HTTP routing
- For non-HTTP protocols (TCP, UDP, gRPC), use a LoadBalancer Service or MetalLB for bare-metal clusters; Ingress is HTTP/HTTPS only
- Ingress vs Gateway API: Gateway API is the next-generation Ingress resource; it supports TCP, UDP, gRPC, header-based routing, and more granular role-based access control
- AWS ALB Ingress Controller translates Ingress resources into AWS Application Load Balancers; NGINX Ingress Controller runs an NGINX reverse proxy inside the cluster

### Q20: What is a StatefulSet and when do you need one?
**Answer:**
- StatefulSet manages stateful applications; provides stable, unique network names (pod-0, pod-1, pod-2), stable persistent storage (each Pod gets its own PersistentVolumeClaim), and ordered, graceful deployment and scaling
- Use StatefulSets for: databases (PostgreSQL, MySQL, MongoDB), message brokers (Kafka, RabbitMQ), distributed coordination services (etcd, ZooKeeper), any application that requires stable identity and persistent storage
- Each Pod in a StatefulSet gets a PersistentVolumeClaim backed by a PersistentVolume; volumes are not shared across Pods and survive Pod restarts
- Scaling is ordered: Pods are created in order (pod-0, pod-1, pod-2) and deleted in reverse order (pod-2, pod-1, pod-0); this is critical for distributed systems that require ordered startup
- StatefulSets do not handle automatic failover or leader election; use operators (PostgreSQL Operator, MongoDB Operator, Kafka Strimzi Operator) for automated operations on stateful workloads
- Headless Service (clusterIP: None) is required for StatefulSets: each Pod gets a DNS entry like pod-0.statefulset-name.namespace.svc.cluster.local
- Use PodManagementPolicy: OrderedReady (default, serial) or Parallel (faster scaling but requires the application to handle unordered startup)

### Q21: How do you troubleshoot a Pod stuck in CrashLoopBackOff?
**Answer:**
- Check pod events: kubectl describe pod <name> shows the last few container states, exit codes, and reasons (e.g. OOMKilled, Error, CrashLoopBackOff)
- Check current logs: kubectl logs <name> shows stdout/stderr from the most recent container run
- Check previous container logs: kubectl logs <name> --previous shows logs from the container that crashed before the current one (useful when the current container crashes too quickly to log anything)
- Common causes: missing environment variables (check with kubectl exec or kubectl describe), failed readiness/liveness health checks (check probe configuration), database connection errors (verify the DB is running and credentials are correct), file permission issues (check securityContext and volume mount permissions), OOMKilled (check memory limits with kubectl top pod and increase limits or fix memory leaks)
- Check resource limits: kubectl top pod shows actual CPU/memory usage; if usage consistently approaches the limit, the container is OOMKilled and restarted
- Check init containers: kubectl describe pod shows init container status; if an init container fails, the main container never starts
- Use kubectl get events --field-selector reason=BackOff --sort-by=.lastTimestamp to see crash loop patterns across the cluster
- Temporarily override the command to debug: set command to sleep 3600 and exec into the container to inspect the filesystem, config, and environment

---

## Cloud and Infrastructure as Code (5 Questions)

### Q22: What are the core AWS services an AI engineer should know?
**Answer:**
- EC2 (Elastic Compute Cloud): virtual machines; use for custom ML training environments, GPU instances (p3 with V100, g4 with T4, g5 with A10G, p4d with A100, p5 with H100); configure security groups, key pairs, and IAM roles
- S3 (Simple Storage Service): object storage with virtually unlimited capacity; store training datasets, model artifacts, checkpoint files; use S3 Intelligent-Tiering for cost optimization; enable versioning for data protection
- Lambda: serverless compute; run code without provisioning servers; useful for lightweight inference endpoints triggered by API Gateway, data preprocessing on S3 events, or scheduled batch jobs
- RDS (Relational Database Service): managed PostgreSQL or MySQL; handles backups, patching, replication, and failover; use for application metadata, user accounts, experiment tracking
- IAM (Identity and Access Management): define fine-grained permissions for users, groups, roles, and services; follow least-privilege principle; use IAM roles for EC2 instances and Lambda functions instead of hardcoded credentials
- VPC (Virtual Private Cloud): isolate resources in private subnets; configure security groups (stateful firewall) and network ACLs (stateless firewall); use NAT gateways for outbound internet access from private subnets; use VPC endpoints for S3 and other AWS services to avoid internet traffic

### Q23: How does cloud pricing work and how do you optimize costs?
**Answer:**
- Pay-per-use model: compute billed by the hour or second (EC2, Lambda), storage by GB-month (S3), data transfer by GB (outbound), requests per 1000 (S3, API Gateway)
- Reserved Instances and Savings Plans: commit to 1-year or 3-year terms for 30-70% discount on EC2, RDS, and other sustained workloads; suitable for baseline capacity
- Spot Instances: up to 90% discount on EC2; the instance can be reclaimed with 2 minutes notice; ideal for fault-tolerant training jobs, batch processing, and non-urgent workloads; use with Spot Fleet or EC2 Auto Scaling for diversification
- S3 Intelligent-Tiering: automatically moves objects between access tiers based on usage patterns; no retrieval fees; ideal for data with unpredictable access patterns
- Monitor with AWS Cost Explorer: visualize spending by service, region, and tag; set budget alerts to get notified before overspending
- Tag all resources for cost allocation: environment, team, project, cost-center; use AWS Cost Allocation Tags for billing reports
- Right-size instances: use CloudWatch metrics to identify underutilized instances; downgrade to smaller instance types; use AWS Compute Optimizer for recommendations

### Q24: What should you know about GPU instances for ML workloads?
**Answer:**
- GPU instance families: p3 (NVIDIA V100, 16GB/32GB VRAM), g4dn (NVIDIA T4, 16GB, cost-effective), g5 (NVIDIA A10G, 24GB, good for inference and fine-tuning), p4d (NVIDIA A100, 40GB/80GB, high-performance training), p5 (NVIDIA H100, 80GB, latest generation for large model training)
- T4 is the most cost-effective GPU for inference workloads; A100 and H100 are for large-scale distributed training
- Use Spot Instances for non-urgent training jobs (up to 90% savings); use On-Demand for inference that must be available 24/7
- GPU instances require NVIDIA drivers and CUDA toolkit; use pre-built Deep Learning AMIs (AWS) or container images with NVIDIA runtime (nvidia-docker)
- Multi-GPU training uses NVLink (intra-node GPU-to-GPU communication, much faster than PCIe) and EFA (Elastic Fabric Adapter, inter-node communication for multi-node training)
- Monitor GPU utilization with nvidia-smi or CloudWatch GPU metrics; low GPU utilization indicates data loading bottlenecks or inefficient model code
- Use Elastic Inference for adding GPU acceleration to EC2 instances at lower cost than full GPU instances; suitable for inference only

### Q25: What is Infrastructure as Code and how does Terraform work?
**Answer:**
- Infrastructure as Code (IaC): manage and provision infrastructure through code and version control instead of manual configuration or click-ops; enables reproducibility, review, and audit
- Terraform: HashiCorp's open-source IaC tool; uses HCL (HashiCorp Configuration Language) to declare desired infrastructure state; supports AWS, Azure, GCP, and 1000+ providers
- Core workflow: terraform init (download providers and modules), terraform plan (preview changes), terraform apply (make changes), terraform destroy (tear down infrastructure)
- Terraform state: a JSON file that maps your code to real infrastructure; tracks resource IDs, attributes, and dependencies; store state remotely (S3 with DynamoDB locking, Terraform Cloud) for team collaboration
- Terraform modules: reusable, composable packages of infrastructure; encapsulate common patterns (VPC module, EKS module, RDS module); publish to the Terraform Registry or keep in a private module registry
- Drift detection: terraform plan detects when real infrastructure has diverged from the declared state; useful for detecting manual changes
- AWS CloudFormation is the AWS-native alternative; Pulumi uses real programming languages (Python, TypeScript, Go) instead of HCL; choose based on team preference and ecosystem

### Q26: What is the difference between IaaS, PaaS, and FaaS?
**Answer:**
- IaaS (Infrastructure as a Service): you manage VMs, networking, storage, and operating system; the provider manages the physical hardware and data center; e.g. EC2, GCE, Azure VMs
- PaaS (Platform as a Service): you manage the application code and data; the provider manages runtime, OS, scaling, and infrastructure; e.g. Heroku, Elastic Beanstalk, App Engine, Railway
- FaaS (Function as a Service): you deploy individual functions or small units of code; the provider manages everything else (server, runtime, scaling, availability); e.g. Lambda, Azure Functions, Cloud Functions
- IaaS gives maximum control and maximum operational burden; you handle OS patching, security hardening, and capacity planning
- PaaS and FaaS reduce operational overhead but limit customization (no custom kernel modules, restricted runtime choices, vendor lock-in)
- For ML workloads: IaaS (EC2 with GPU) for training with full control; FaaS (Lambda, SageMaker Serverless) for lightweight inference; PaaS (SageMaker, Cloud Run) for managed ML pipelines without infrastructure management
- Serverless (FaaS) scales to zero: no traffic means no cost; ideal for intermittent workloads; not ideal for sustained high-throughput workloads where warm-start latency matters

---

## Observability (4 Questions)

### Q27: What are the three pillars of observability?
**Answer:**
- Metrics: numerical measurements aggregated over time (request count, request duration, error rate, CPU utilization, memory usage, queue depth, model inference latency); stored in time-series databases (Prometheus, CloudWatch, Datadog)
- Logs: structured event records with timestamps, severity level (INFO, WARN, ERROR), and contextual data (request ID, user ID, trace ID); stored in centralized logging systems (ELK, Loki, CloudWatch Logs); structured JSON logs are searchable and analyzable
- Traces: end-to-end request flow across multiple services; each span records a single operation with timing, status, and metadata; distributed tracing correlates spans into a complete request trace; tools: Jaeger, Zipkin, AWS X-Ray, OpenTelemetry
- Metrics tell you what is happening (high error rate, elevated latency); logs tell you why (exception stack trace, database connection timeout); traces tell you where the bottleneck is (which service or database query is slow)
- All three pillars are needed for effective debugging in distributed systems; no single pillar alone provides complete visibility
- OpenTelemetry is the emerging standard for collecting metrics, logs, and traces in a vendor-neutral way; instrument once, export to any backend
- Correlate across pillars: include trace ID in logs, include metrics in traces, create log-based metrics for error patterns

### Q28: How do Prometheus and Grafana work together?
**Answer:**
- Prometheus: an open-source time-series database and monitoring system; scrapes metrics endpoints at configured intervals (default 15 seconds); stores time-series data with labels for dimensional querying
- PromQL: Prometheus query language for selecting and aggregating metrics; supports rate(), histogram_quantile(), increase(), and complex arithmetic for SLI calculations
- Grafana: an open-source visualization and dashboard platform; connects to Prometheus (and many other data sources) to create dashboards, panels, and alert rules
- Define alerting rules in Prometheus: threshold-based conditions (error_rate > 0.01 for 5 minutes) that fire alerts to Alertmanager
- Alertmanager: receives alerts from Prometheus; deduplicates, groups, and routes notifications to configured channels (Slack, PagerDuty, email, OpsGenie); supports silencing and inhibition rules
- Exporters: components that expose metrics from third-party systems in Prometheus format; node_exporter for OS metrics, postgres_exporter for PostgreSQL, redis_exporter for Redis, nginx-prometheus-exporter for Nginx
- Service discovery: Prometheus automatically discovers targets via Kubernetes API, Consul, EC2 tags, or static configuration; no manual target management needed

### Q29: How would you set up monitoring for a backend service?
**Answer:**
- Expose a /metrics endpoint using a client library: prometheus_client for Python, prom-client for Node.js, prometheus/client_java for Java; the endpoint returns metrics in Prometheus exposition format
- Instrument standard RED metrics: Rate (requests per second), Errors (error rate), Duration (request latency distribution); also track in-flight requests (currently processing)
- Add request-level metrics: request count by endpoint and status code, request duration histogram (use histogram, not summary, for server-side aggregation), response size histogram
- Add business metrics: active users, queue depth, model inference count, cache hit rate, database connection pool utilization
- Structured logging: include request_id, user_id, trace_id, endpoint, status_code, and duration in every log line; use JSON format for machine parsing
- Create Grafana dashboards organized by layer: service health (RED metrics, p50/p95/p99 latency), infrastructure (CPU, memory, disk, network), dependencies (database query latency, cache hit rate, external API latency)
- Set alerts based on symptoms, not causes: error rate > 1% for 5 minutes, p99 latency > 500ms for 10 minutes, pod restarts > 3 in an hour, disk usage > 85%, certificate expiry < 30 days

### Q30: What are SLIs, SLOs, and SLAs?
**Answer:**
- SLI (Service Level Indicator): a quantitative metric that measures a specific aspect of service behavior from the user's perspective; examples: availability (percentage of successful requests), latency (percentage of requests served within N seconds), correctness (percentage of requests returning correct results)
- SLO (Service Level Objective): a target value for an SLI that the team commits to maintaining; examples: 99.9% availability (allows ~43 minutes of downtime per month), p99 latency < 500ms, error rate < 0.1%
- SLA (Service Level Agreement): a contractual commitment to customers with financial consequences if SLOs are breached; typically more relaxed than internal SLOs to provide a safety margin
- Error budget: 100% minus the SLO; if the SLO is 99.9%, the error budget is 0.1% (about 43 minutes per month); when the error budget is exhausted, stop shipping features and focus exclusively on reliability improvements
- SLIs should be based on user experience, not infrastructure metrics: "what percentage of users can successfully search?" is a better SLI than "what is the average CPU utilization?"
- SLI selection: pick 2-3 SLIs per service that capture the most important user-facing behaviors; do not try to measure everything
- Use burn rate to track error budget consumption: a burn rate of 2x means the error budget is being consumed twice as fast as expected; alert when burn rate exceeds thresholds (14.4x for 1-hour window, 6x for 6-hour window)

---

## Deployment and Ops (6 Questions)

### Q31: Docker Compose vs Kubernetes - when do you use each?
**Answer:**
- Compose: single-host container orchestration declared in a YAML file; it starts/stops services, wires ports, volumes, env, and dependencies in order; perfect for local dev, tests, and small single-server deployments
- Kubernetes: multi-node cluster orchestration with self-healing (restart/replace failed Pods), horizontal autoscaling (HPA), rolling updates, service discovery, and declarative config management at scale
- Compose does not cross nodes: if the host dies, all services die with it; there is no reschedule, no failover, no autoscaling - it is a process runner, not a platform
- Kubernetes converges on desired state: a Deployment declares replicas, and the controller keeps reality matching it - replacing crashed Pods, scaling on HPA, and letting labels + label selectors decouple routing across versions
- Effort trade-off: Compose is an afternoon; Kubernetes is weeks to months; run a single-server workload on Compose and adopt k8s only when you need high availability, scaling, or multi-team/multi-region operation
- You can run Compose on a single k8s node (kind, minikube, k3s) for local work, but production HA wants a managed cluster (EKS, AKS, GKE) with at least 3 nodes
- In practice a stack often starts on Compose and graduates: first a single-node k8s (k3s/kind) for the same declarative YAML, then a managed multi-node cluster; the Dockerfile stays untouched the whole way
- Kubernetes adds operational surface: RBAC, service accounts, quota, node draining - so the decision is not only "how many replicas" but "who runs the platform"; a team of one should weigh that cost honestly
- Compose supports docker compose up --scale app=3 for quick horizontal testing; it is handy for load tests but still single-host, so it is a preview of scale, not a production scaling mechanism
- Both are declarative and run the same images; porting a stack means splitting one docker-compose.yml into Deployment + Service + ConfigMap + Secret manifests, which is mechanical but not free
- Interview answer: Compose for dev/test/small stable workloads; Kubernetes when traffic, scale, and the team size demand self-healing and horizontal scaling

### Q32: Canary vs Blue-Green vs Rolling deployment - how do they compare?
**Answer:**
- Rolling: replace old instances with new ones incrementally (e.g. one-third at a time); the Kubernetes default with maxUnavailable/maxSurge controls; no extra infrastructure, but old and new code coexist during the rollout
- Blue-Green: two full environments - blue (current) and green (new); traffic switches atomically from blue to green at the load balancer; instant cutover, instant rollback (switch back), and zero mixed-version traffic
- Canary: route a small real-traffic slice (1-5%) to the new version while the rest hits the old; compare error rate and latency before ramping to 25%, 50%, 100%; needs traffic-splitting (service mesh, Argo Rollouts, LB weights)
- Blue-green shines for big visual/UI revamps and DB migrations because there is a single clean before/after moment and rollback is flipping one switch
- Canary is the best answer when you need real-user evidence before full rollout: a subtle regression shows up at 1-5% before it reaches everyone
- Rolling minimizes idle capacity cost but has no binary moment, so rollback means another rolling deploy back to the previous image (slower than a blue-green switch)
- Tooling: native rolling updates in Kubernetes; Argo Rollouts for canary with metric analysis; Istio/NGINX + Flagger for automatic traffic splitting and canary analysis
- Every strategy needs a health-gate: continue the ramp only while error rate and latency stay inside SLO; blue-green needs one gate at cutover, canary needs one per increment
- Failed-deploy detection: watch error rate, p99 latency, and success rate of the /health check; a canary that trips the gate at 1% avoids the stage where a rolling update would have already served the bad build to 50% of users
- Cost footnote: blue-green doubles environment cost for the deployment window; canary adds negligible cost but needs the traffic-splitting machinery; rolling is cheapest, which is why it is the default
- Interview answer: blue-green = fastest rollback, canary = safest validation, rolling = cheapest; pick by balancing rollback speed, cost tolerance, and whether users will notice the change

### Q33: How do you monitor CPU and memory of an application?
**Answer:**
- Two layers matter: container/host resource usage and in-process usage - a memory leak shows up in container memory while CPU hotspots show in process-level metrics
- Container view: in Kubernetes use kubectl top pod (needs metrics-server) for live usage and kubectl describe node for node capacity vs requests; a Pod running at its limit is what gets OOMKilled
- Prometheus side: node_exporter scrapes host CPU (node_cpu_seconds_total) and memory (node_memory_MemAvailable_bytes); cAdvisor (embedded in kubelet) exposes per-container container_cpu_usage_seconds_total and container_memory_working_set_bytes
- Process view: expose process_resident_memory_bytes and process_cpu_seconds_total in your /metrics endpoint; Python: psutil/resource.getrusage; Java: Prometheus JMX exporter (report GC time too); Node: process.memoryUsage()
- CPU interpretation: sustained >80% of the CPU limit suggests a real bottleneck (time to scale out or optimize); brief bursts to the limit are normal; GC/allocator thrash also spikes CPU without productive work
- Memory interpretation: the metric that triggers OOMKill is the cgroup memory limit, not RSS or virtual; monotonic growth between deploys is a leak, and a sawtooth pattern (growth then GC/restart drop) is normal
- Requests vs limits: requests drive scheduling and HPA scaling decisions; limits define the enforcement ceiling - set both, and keep limits reasonably above steady-state usage to avoid spurious OOMKills
- Alerts that matter: CPU > 85% of limit for 15 minutes, memory > 85% of limit for 15 minutes, container restarts from OOMKilled more than 2/hour, and a 24-hour monotonic memory growth trend
- Request vs limit debug signal: frequent OOMKilled with memory hovering at the limit means the limit itself is too low; frequent evictions with memory well under it points to node pressure or request misallocation
- Retention and cost: keep raw CPU/memory series at high resolution for 1-2 weeks and downsample beyond that; per-container series multiply with replica count, so dashboard with labels but alert on aggregates
- The metrics-server (kubectl top) returns current usage but keeps no history: pair it with Prometheus scrapes for trends; a single snapshot cannot tell you whether usage is a spike or a runaway
- Interview answer: scrape per-container via cAdvisor/kubelet, per-process via /metrics, and alert on sustained saturation plus restart frequency rather than single spikes

### Q34: How do you handle secrets in CI/CD pipelines?
**Answer:**
- Never put secrets in source code, pipeline YAML, Docker ENV/build args (they persist in image history), logs, or echo a variable in a step script
- Store them in the CI secret store: GitHub Actions Secrets, GitLab CI/CD variables (masked + protected), Jenkins credentials store, or CircleCI contexts - all inject by reference, never by value in the workflow file
- Inject as env vars: inline them as ${{ secrets.X }} at the step level and let the runner set them; secret values are masked in logs, but a printf of a substring still leaks, so never print them
- Use OpenID Connect (OIDC) instead of long-lived credentials: GitHub Actions to AWS via the oidc role assumption, GitLab to GCP/Azure identity federations - the pipeline mints short-lived credentials, so there is no standing key to steal
- For production runtime secrets, generate them in the pipeline and write them into the platform store (AWS Secrets Manager, k8s Secret via SOPS/sealed-secrets, Vault) rather than pasting them by hand
- Scope secrets to environments: production secrets must not be readable from a pull-request pipeline; use environment-scoped and protected variables plus branch protection
- Rotate on a schedule and immediately on offboarding or a suspected breach; rotation is easier with OIDC (nothing static) or Vault dynamic secrets, which mint short-lived DB credentials per job
- Verify nothing leaks on pull requests: third-party actions can dump env vars; pin actions to full commit SHAs, review the workflows diff on PRs, and use separate release jobs that are sealed from untrusted code
- The build artifact should not carry secrets either: prefer ARG with a secret-mount build (BuildKit --secret) over ENV ARG, which bakes values into image layers that any image scanner can read
- Interview answer structure: central store -> inject by reference -> prefer OIDC short-lived identity -> scope and rotate -> never log

### Q35: How do you deploy a REST API with zero downtime?
**Answer:**
- Prerequisite: the API must be stateless and health-checked; sessions, cache, and queue state live in Redis/DB/object storage so every instance is disposable and interchangeable
- Rolling or blue-green behind a load balancer: the LB drains in-flight connections from old instances (connection draining / drain_timeout) and health-checks new instances before routing traffic to them
- Kubernetes pattern: two Deployments behind one Service for blue-green, or a rolling update with maxSurge 25% + maxUnavailable 0%; readiness gates ensure a Pod receives traffic only after it is actually ready
- The database is almost always the hard part: keep migrations backward compatible by expand-and-contract - add the column/table in release N, backfill it, switch code, then drop the old schema only in a later release
- A destructive migration is what makes rollback impossible; never drop a column or rename a table in the same deployment as the code that stops using it
- Readiness endpoint: return 503 while a dependency is down so the LB stops sending that instance traffic; liveness is separate - it tells the orchestrator whether to restart the container, and should not depend on the DB
- Smoke tests after cutover: hit /health directly (not through the LB), exercise a couple of critical-path requests, and compare error rate and latency against the previous version before fully scaling out
- Have a rehearsed rollback: reverse the LB switch or kubectl rollout undo, and expect the schema change to be additive so old code still runs against it; practice the rollback in staging before production
- Long-lived connections matter too: WebSockets and keep-alive streams are drained differently; set a drain timeout and an application-level grace period for in-flight work to gracefully signal shutdown (SIGTERM handler)
- Zero-downtime needs version-compatible infra: ConfigMap/Secret changes are picked up by new Pods, so ship config with the release, not by mutating a running Deployment, or rollback becomes inconsistent
- Traffic shaping details: set LB health-check interval lower than the drain time, mark old instances unhealthy after the load balancer's disable, and keep the old version warm for a widening rollback window rather than tearing it down instantly
- Interview answer: stateless app + LB with draining + backward-compatible DB migrations + readiness gates + smoke tests; the two things that actually break zero-downtime are the schema and long-lived connections - name both

### Q36: Why does Prometheus favor a pull model over push?
**Answer:**
- Pull: Prometheus polls each target's /metrics HTTP endpoint every scrape_interval (default 15s); the target is passive and only needs to expose a metrics endpoint
- Push (statsd, InfluxDB): targets actively send metrics to a central collector on their own schedule; the collector assumes targets exist and cannot tell a silent target from an absent one
- Pull pros: targets are discovered automatically (Kubernetes API, EC2 tags, Consul, DNS); being actively scraped proves the job is alive - a scrape timeout shows up immediately in the up{} metric
- The exporter pattern makes pull reusable: node_exporter exposes host metrics, postgres_exporter exposes PostgreSQL metrics - instrumentation is independent of the collector, so any Prometheus in the network can scrape it
- Pull con: targets behind NAT/firewalls are unreachable; the fix is an exporter or a Prometheus instance colocated in the same network, which is how k8s does it (kubelet scrapes on the node)
- A local canary Prometheus during development validates scrapes with zero configuration - push models need a target listener running before the app can send
- Push is still the right call for short-lived batch jobs (cron, Lambda) that finish before the next scrape tick; the standard pattern is the Pushgateway, where such jobs push once
- Prometheus itself is stateless-scraping-only: scrapes are requests from the server, so no agent SDK work at the edge, and one target can be scraped by several Prometheus instances without coordination or double-counting
- Redundancy note: in a push world you need at least two active collectors or you get split-brain metric streams; in a pull world a second Prometheus just scrapes the same targets and acts as a hot spare
- Federation is a pull-native pattern: a central Prometheus pulls aggregates from regional ones, so the topology stays pull-based all the way to the top instead of chaining agents
- Interview-from-cold recall: remember the acronym-less mnemonic - pull = Prometheus knows if a target died (up{}), exporter = any collector can read it, Pushgateway = only for batch jobs
- Push pros: firewalled or ephemeral workloads can emit metrics without being reachable; serverless functions do not need to be up when the collector polls
- Interview answer: pull wins because it makes running instances observable (up{}), standardizes the /metrics interface, and decouples instrumentation from any specific collector; Pushgateway covers the short-lived-job exception

---

## Summary

```
Category               Questions
─────────────────────────────────
CI/CD                   6 questions
Docker                  7 questions
Kubernetes              8 questions
Cloud and IaC           5 questions
Observability           4 questions
Deployment and Ops      6 questions
Total                  36 questions
```
