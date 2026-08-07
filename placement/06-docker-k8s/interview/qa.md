# Docker, K8s & Cloud — Interview Q&A

## Q1: What's the difference between a Docker image and a container?
**A**: An image is a read-only template with the app code, dependencies, and config—like a class definition. A container is a running instance of an image—like an object. You can have multiple containers from the same image.

## Q2: Explain the difference between COPY and ADD in a Dockerfile.
**A**: COPY copies files from the host into the image. ADD does the same but also supports URLs and automatic tar extraction. Best practice is to use COPY unless you specifically need ADD's extra features, since COPY is more explicit and predictable.

## Q3: What is a Kubernetes Pod?
**A**: A Pod is the smallest deployable unit in K8s—a group of one or more containers sharing the same network namespace, storage volumes, and lifecycle. Containers in a Pod communicate via localhost and are scheduled together on the same node.

## Q4: How does a Kubernetes Service work?
**A**: A Service provides a stable IP and DNS name to access a set of Pods, abstracting Pod IP changes. It uses label selectors to find target Pods and supports types: ClusterIP (internal), NodePort (external on node port), LoadBalancer (cloud LB), and Ingress (HTTP routing).

## Q5: What's the difference between a Deployment and a StatefulSet?
**A**: Deployment manages stateless apps—all Pods are interchangeable, scaling is fast, and updates are rolling. StatefulSet manages stateful apps (databases) with stable network identities, ordered deployment/scaling, and persistent storage per Pod.

## Q6: How do you scale a deployment in Kubernetes?
**A**: Use `kubectl scale deployment myapp --replicas=5` for manual scaling, or set up HorizontalPodAutoscaler (HPA) based on CPU/memory metrics. HPA automatically adjusts replicas to meet demand within configured min/max limits.

## Q7: Explain Docker multi-stage builds.
**A**: Multi-stage builds use multiple `FROM` statements in one Dockerfile to separate build and runtime environments. The build stage compiles code with SDKs/tools, then the final stage copies only the artifact into a minimal base image (e.g., `alpine`), reducing image size.

## Q8: What is a ConfigMap and how is it different from Secrets?
**A**: ConfigMap stores non-sensitive config as key-value pairs (env vars, config files). Secrets store sensitive data (passwords, tokens) with base64 encoding and optional encryption at rest. Both can be mounted as volumes or environment variables in Pods.

## Q9: How does a Load Balancer differ from an Ingress?
**A**: A LoadBalancer Service provisions a cloud load balancer with a single external IP per service. An Ingress provides HTTP/HTTPS routing to multiple services under one IP, with path-based routing, TLS termination, and virtual hosting.

## Q10: What's the purpose of a readiness probe vs a liveness probe?
**A**: Readiness probe checks if a Pod is ready to serve traffic—if it fails, the Pod is removed from Service endpoints. Liveness probe checks if the Pod is healthy—if it fails, K8s restarts the container. Use readiness for startup delays, liveness for deadlock detection.
