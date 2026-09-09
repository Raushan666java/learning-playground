# Cloud for AI Engineers Interview Q&A

> 15 questions covering AWS, Azure, GCP for AI/ML engineer interviews.

---

## Q1: Why do AI engineers need cloud skills?

AI models need compute (GPUs), storage (datasets), and deployment ( APIs). Cloud provides all three on-demand.

**Without cloud:** Buy $10K GPUs, manage servers, handle scaling.
**With cloud:** Pay per use, auto-scale, deploy in minutes.

Every AI job listing mentions AWS/Azure/GCP. It's no longer optional.

---

## Q2: What are the main cloud services for AI/ML?

| Service | AWS | Azure | GCP |
|---------|-----|-------|-----|
| Compute (VMs) | EC2 | Virtual Machines | Compute Engine |
| GPU Instances | p3, p4, g5 | NC, ND series | A2, G2 |
| Managed ML | SageMaker | Azure ML | Vertex AI |
| LLM APIs | Bedrock | Azure OpenAI | Vertex AI Gemini |
| Vector DB | OpenSearch | Azure AI Search | AlloyDB |
| Storage | S3 | Blob Storage | Cloud Storage |
| Containers | ECS, EKS | AKS | GKE |
| Serverless | Lambda | Functions | Cloud Functions |

---

## Q3: How do you deploy a FastAPI app on AWS?

```bash
# Option 1: EC2 (simple)
# Launch t3.medium instance, install Python, run uvicorn

# Option 2: ECS with Docker (production)
# 1. Build Docker image
docker build -t my-api .
docker tag my-api:latest 123456789.dkr.ecr.us-east-1.amazonaws.com/my-api:latest
docker push 123456789.dkr.ecr.us-east-1.amazonaws.com/my-api:latest

# 2. Create ECS cluster, task definition, service
# 3. Add Application Load Balancer
# 4. Set auto-scaling policy
```

**Cost:** t3.medium ~$30/month, Fargate ~$50-100/month depending on traffic.

---

## Q4: How do you deploy a FastAPI app on Azure?

```bash
# Option 1: Azure Container Instances (simplest)
az container create \
  --resource-group myRG \
  --name my-api \
  --image my-api:latest \
  --ports 8000 \
  --dns-name-label my-api

# Option 2: Azure App Service (managed)
az webapp create \
  --resource-group myRG \
  --plan myPlan \
  --name my-api \
  --deployment-container-image-name my-api:latest

# Option 3: AKS (Kubernetes, production)
```

---

## Q5: How do you deploy on GCP?

```bash
# Option 1: Cloud Run (simplest, serverless)
gcloud run deploy my-api \
  --image gcr.io/my-project/my-api \
  --platform managed \
  --port 8000 \
  --allow-unauthenticated

# Option 2: GKE (Kubernetes)
gcloud container clusters create my-cluster
gcloud container clusters get-credentials my-cluster
kubectl apply -f deployment.yaml
```

**Cloud Run** is the easiest: auto-scales to zero, pay per request.

---

## Q6: How do you use managed ML services?

**AWS SageMaker:**
```python
import sagemaker
from sagemaker.sklearn.estimator import SKLearn

estimator = SKLearn(
    entry_point="train.py",
    role=sagemaker.get_execution_role(),
    instance_type="ml.g4dn.xlarge",
    instance_count=1
)
estimator.fit({"train": "s3://my-bucket/data/"})
```

**Azure ML:**
```python
from azureml.core import Workspace, Experiment, ScriptRunConfig

ws = Workspace.from_config()
config = ScriptRunConfig(source_directory=".", script="train.py", compute="gpu-cluster")
experiment = Experiment(ws, "my-experiment")
experiment.submit(config)
```

**GCP Vertex AI:**
```python
from google.cloud import aiplatform

aiplatform.init(project="my-project", region="us-central1")
job = aiplatform.CustomTrainingJob(
    display_name="my-training",
    script_path="train.py",
    container_uri="us-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-13:latest"
)
job.run(replica_count=1, machine_type="n1-standard-8")
```

---

## Q7: How do you manage secrets in cloud?

Never hardcode API keys. Use cloud secret managers:

| Service | AWS | Azure | GCP |
|---------|-----|-------|-----|
| Secret Manager | Secrets Manager | Key Vault | Secret Manager |

**AWS example:**
```python
import boto3

client = boto3.client("secretsmanager")
response = client.get_secret_value(SecretId="my-api-key")
secret = response["SecretString"]
```

**In Docker/K8s:** Mount secrets as environment variables or volume mounts.

---

## Q8: How do you set up monitoring for AI apps?

**Three pillars:**

1. **Metrics:** CloudWatch (AWS), Azure Monitor, Cloud Monitoring (GCP)
   - Request latency, error rate, GPU utilization, model inference time

2. **Logs:** CloudWatch Logs, Azure Log Analytics, Cloud Logging
   - Application logs, error traces, request/response logs

3. **Traces:** X-Ray (AWS), App Insights (Azure), Cloud Trace (GCP)
   - End-to-end request flow, bottleneck identification

**Key AI metrics:**
- Model inference latency (p50, p95, p99)
- Tokens per second (for LLMs)
- GPU memory utilization
- Queue depth (for batch processing)

---

## Q9: How do you handle auto-scaling for AI inference?

```yaml
# AWS ECS auto-scaling
ScalingPolicy:
  TargetTrackingScaling:
    TargetValue: 70.0  # CPU utilization
    ScaleInCooldown: 300
    ScaleOutCooldown: 60

# Or scale on custom metric (inference queue depth)
CustomMetric:
  MetricName: InferenceQueueDepth
  TargetValue: 10.0
```

**GPU scaling tip:** GPUs are expensive. Scale based on queue depth, not CPU. Keep warm instances for low latency.

---

## Q10: What is serverless and when to use it for AI?

Serverless = no server management. Pay per request.

**AWS Lambda:** Good for light inference (< 100ms). Max 15 min timeout.
**Azure Functions:** Same constraints.
**GCP Cloud Run:** Best for AI. Supports GPU, longer timeouts.

**When to use:** API endpoints, data preprocessing, scheduled jobs.
**When NOT to use:** Long training jobs, large batch processing, GPU-heavy workloads.

---

## Q11: How do you reduce cloud costs for AI?

1. **Spot/Preemptible instances:** 60-80% cheaper for training
2. **Right-size instances:** Don't use p4d.24xlarge for a 7B model
3. **Auto-scaling:** Scale to zero when idle
4. **Reserved instances:** 1-year commit = 30-40% savings
5. **S3 lifecycle policies:** Move old data to cheaper storage classes
6. **Batch inference:** Process during off-peak hours

**Example:** Training on spot A100 ($1/hr) vs on-demand ($4/hr) = 75% savings.

---

## Q12: How do you set up CI/CD for AI apps on cloud?

```yaml
# GitHub Actions -> ECR -> ECS
name: Deploy
on:
  push:
    branches: [main]
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Build image
        run: docker build -t my-api .
      - name: Push to ECR
        run: |
          aws ecr get-login-password | docker login --username AWS --password-stdin 123456789.dkr.ecr.us-east-1.amazonaws.com
          docker tag my-api:latest 123456789.dkr.ecr.us-east-1.amazonaws.com/my-api:latest
          docker push 123456789.dkr.ecr.us-east-1.amazonaws.com/my-api:latest
      - name: Deploy to ECS
        run: aws ecs update-service --cluster my-cluster --service my-service --force-new-deployment
```

---

## Q13: How do you handle data storage for AI?

| Data Type | Best Storage | Cost |
|-----------|-------------|------|
| Training data | S3/Blob/Cloud Storage | $0.02/GB/month |
| Vector embeddings | Pinecone/Weaviate/managed | $70+/month |
| Model artifacts | S3 with versioning | $0.02/GB/month |
| Logs | CloudWatch/Log Analytics | $0.50/GB ingested |
| Feature store | SageMaker Feature Store | Variable |

**Best practice:** Keep raw data in cheap storage, processed data in fast storage.

---

## Q14: How do you secure AI APIs on cloud?

1. **API Gateway:** Rate limiting, authentication, throttling
2. **IAM:** Least-privilege access for services
3. **VPC:** Private subnets for model servers
4. **WAF:** Web Application Firewall for attack prevention
5. **CORS:** Restrict origins for web clients
6. **HTTPS:** Always encrypt in transit

**For LLM APIs:** Add input validation, output filtering, prompt injection protection.

---

## Q15: Cloud certification roadmap for AI engineers?

**Recommended path:**
1. **AWS Cloud Practitioner** (1-2 weeks) - basics
2. **AWS Machine Learning Specialty** (4-6 weeks) - AI focus
3. **Azure AI Engineer Associate** (4-6 weeks) - if using Azure OpenAI
4. **GCP Professional ML Engineer** (4-6 weeks) - if using Vertex AI

**Most valuable:** AWS ML Specialty or Azure AI Engineer (most jobs use these).

---

## Q16: S3 vs EBS vs EFS — which storage for which job?

| Storage | Scope | Use Case | Key Property |
|---------|-------|----------|--------------|
| S3 | Object, region + bucket | Datasets, model artifacts, backups, static sites | Infinite scale, REST API, lifecycle tiers |
| EBS | Block, one AZ, one EC2 instance | Database data files, boot volumes | Fast, consistent, single-machine attached |
| EFS | File, multi AZ, many instances | Shared code/data across instances, ML training shared mount | NFS protocol, auto-scales |

**Rules of thumb:** S3 for everything durable and AI-related (raw data, checkpoints, models). EBS for a database's data directory (needs low-latency block IO). EFS when multiple instances or containers must read/write the same files (distributed training with shared checkpoints). EBS snapshots → S3 for cheap backup. For GPU training at scale, consider FSx for Lustre when IOPS matter.

---

## Q17: What is a VPC and how do you design one for a secure AI workload?

A Virtual Private Cloud (VPC) is your logically isolated network inside AWS. Core components: CIDR ranges, subnets (public/private per AZ), route tables, Internet Gateway (public egress/ingress), NAT Gateway (private egress only), Security Groups (instance-level firewall, allow-list stateful) and Network ACLs (subnet-level firewall, stateless).

**Secure design for a model-serving stack:**
- Public subnet: ALB + NAT Gateway (received traffic).
- Private subnet: API servers + inference instances (no inbound from internet).
- Managed DB (RDS) + Redis in their own private subnets, reachable only from app security group.
- All outbound internet from private subnets goes through NAT with egress filtering.
- "X on the internet can't reach us, we can reach the internet, nothing spins up without IAM policy + security group."

---

## Q18: How does IAM work and what is least privilege?

IAM (Identity and Access Management) centers on identities (users, groups, roles), policies (JSON that grants or denies actions on resources), and resources themselves. A **role** is an identity you attach to an AWS service (EC2, Lambda) or federated user — the instance automatically gets temporary credentials via STS. **Policies** use `Allow`/`Deny` statements with `Action` and `Resource` and optional `Condition`. Least privilege means: grant only the actions on only the resources the workload needs, deny `*` on billing/critical buckets, add conditions (IP range, MFA, tag), and audit with `iam PolicySimulator` / `Access Analyzer`.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": ["s3:GetObject", "s3:PutObject"],
      "Resource": ["arn:aws:s3:::ml-bucket/training/*"]
    },
    {
      "Effect": "Deny",
      "Action": "*",
      "Resource": "*",
      "Condition": {"Bool": {"aws:MultiFactorAuthPresent": "false"}}
    }
  ]
}
```

---

## Q19: Serverless tradeoffs — when is Lambda the wrong choice?

Lambda excels at: short-lived (≤15 min), event-driven, bursty, stateless work — resizing images on S3 upload, CRON jobs, API backends with low concurrency, Kinesis/DynamoDB stream processing. Warm vs cold starts still vary (add Provisioned Concurrency for latency-sensitive paths). Make wrong choices when: GPU workloads (no GPU on Lambda), long-running training, WebSockets holding thousands of connections, >128MB payloads, multi-second warm execution a thousand times per minute. These are better on ECS/Fargate, EKS, or SageMaker.

---

## Q20: Multi-cloud and lock-in — how do you think about it?

Multi-cloud (AWS + GCP + Azure) buys bargaining power and regional resilience, but costs 2-3x operational overhead (two IAM systems, two CI/CD pipelines, two monitoring stacks). Most orgs are single-cloud with a polycloud escape hatch: keep code portable (Docker images, Terraform, Kubernetes, S3-compatible object storage: MinIO/Garage), and keep storage/state in the cloud; only the app code is portable. Practical stance: "default single cloud, design for portability, use cloud-specific managed services only where they genuinely save engineering time."

---

## Q21: How do you build for failover and disaster recovery?

RTO/RPO first, then architecture. Patterns from cheapest to most robust:
1. **Backup + restore** (S3 + RDS automated snapshots): RPO hours, RTO hours. Cheapest.
2. **Pilot light**: small always-on stack (VPC + replicate data + small staging) scaling up on failover. RPO minutes, RTO ~30-60 min.
3. **Warm standby**: scaled-down active stack in a second region, promote on failover.
4. **Multi-site active-active**: both regions serve traffic. Best RTO/RPO (~seconds), most expensive and hardest.

Assumptions to test: restore an RDS snapshot and verify the app boots; run a chaos drill where the primary AZ disappears; automate failover with Route53 health checks / Aurora Global Database.

```bash
# Foundational pieces every design must cover
# - Multi-AZ database (RDS multi-AZ / Aurora)
# - Route53 health checks + failover policy
# - EBS snapshots / S3 versioning + lifecycle
# - Infrastructure as code (Terraform/CloudFormation) so recovery = redeploy
```

---

## Common Mistakes

**1. Not using IAM roles for EC2 instances**
```bash
# WRONG: hardcoded AWS credentials in code
aws_access_key = "AKIAIOSFODNN7EXAMPLE"

# RIGHT: attach an IAM role to the instance
# No credentials needed in code — the SDK picks up the role automatically
```

**2. Storing training data on the root EBS volume**
Root volumes are small (8-30GB), expensive (gp3), and lost on instance termination. Store datasets on S3, mount via `aws s3 sync` or use EFS for shared access. Use separate, larger EBS volumes (gp3, cheaper per GB) only when local SSD speed is needed.

**3. Not setting lifecycle policies on S3 buckets**
```json
{
  "Rules": [
    {
      "ID": "MoveToGlacier",
      "Status": "Enabled",
      "Transitions": [
        { "Days": 90, "StorageClass": "GLACIER" }
      ],
      "Expiration": { "Days": 365 }
    }
  ]
}
```
Raw training data from 6 months ago sitting in S3 Standard costs $0.023/GB/month. S3 Glacier Instant Retrieval costs $0.004/GB/month — 83% cheaper.

**4. Using default VPC security groups**
Default security groups allow all inbound traffic from within the same group. In production: create custom security groups with explicit inbound rules. Only allow traffic on ports your application actually uses.

**5. Forgetting to enable deletion protection on production databases**
```bash
# WRONG: accidentally deleting a production RDS instance
aws rds delete-db-instance --db-instance-identifier prod-db

# RIGHT: enable deletion protection first
aws rds modify-db-instance \
  --db-instance-identifier prod-db \
  --deletion-protection \
  --apply-immediately
```

**6. Granting "*" in IAM policies without review**
```json
# WRONG: over-privileged role
{"Effect": "Allow", "Action": "*", "Resource": "*"}

# RIGHT: scoped to what the service actually needs
{"Effect": "Allow", "Action": ["sqs:SendMessage"],
 "Resource": ["arn:aws:sqs:us-east-1:123456789012:jobs"]}
```

**7. Ignoring egress of model servers (data exfiltration)**
Block public internet egress from inference instances; route through a NAT with allow-lists. HTTP(S) egress to non-allow-listed hosts is how compromised models leak training data. Use S3 VPC endpoints for communication with storage to stay entirely inside AWS.

**8. Not testing disaster recovery until an outage**
Run a quarterly failover game: restore from snapshot, point DNS at the recovery region, observe the RTO you actually hit. The first failover you attempt for real during an incident is the one you haven't rehearsed.

---

## Chapter Quiz (5 MCQ)

**Q1: Which AWS service is best for running a GPU-based inference endpoint with auto-scaling?**
- A) EC2 (manual scaling)
- B) Lambda (no GPU support)
- C) SageMaker or ECS with GPU instances
- D) S3 (storage only)

**Answer: C**

**Q2: What is the primary advantage of spot instances for AI training?**
- A) Guaranteed uptime
- B) 60-80% cost savings
- C) Faster network
- D) More GPU memory

**Answer: B**

**Q3: Which Azure service provides managed Kubernetes?**
- A) Azure Container Instances
- B) Azure Functions
- C) Azure Kubernetes Service (AKS)
- D) Azure App Service

**Answer: C**

**Q4: For a serverless AI inference endpoint on GCP, which service is best?**
- A) Compute Engine
- B) GKE
- C) Cloud Run
- D) Cloud Storage

**Answer: C**

**Q5: What is the purpose of an IAM role attached to an EC2 instance?**
- A) To set the instance hostname
- B) To grant AWS permissions without hardcoding credentials
- C) To configure networking
- D) To enable monitoring

**Answer: B**

---

## Summary

Cloud interviews for AI engineers focus on three areas: deployment (EC2/ECS/Lambda vs Cloud Run vs AKS), cost optimization (spot instances, right-sizing, lifecycle policies), and AI-specific infrastructure (GPU instances, SageMaker/Vertex AI, vector databases). The ability to map a business requirement to specific cloud services — and explain the cost tradeoffs — is what interviewers evaluate.

## Key Takeaways

- IAM roles eliminate hardcoded credentials; always prefer roles over access keys.
- Spot/preemptible instances save 60-80% on training; use them for fault-tolerant workloads.
- S3 lifecycle policies move old data to cheaper storage classes automatically.
- Cloud Run (GCP) is the easiest serverless option for AI inference with GPU support.
- SageMaker, Azure ML, and Vertex AI are the managed ML platforms for each cloud.
- Monitor GPU utilization, inference latency, and queue depth — not just CPU.
- Enable deletion protection on production databases before you need it.

---

## Next

- See [06-docker-k8s/practice/](../06-docker-k8s/practice/) for hands-on cloud exercises
- Review [qa.md](qa.md) and [qa-deep.md](qa-deep.md) for Docker and Kubernetes Q&A
- Check the cloud infrastructure book for advanced networking, security, and deployment patterns
