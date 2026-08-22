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

aiplatform.init(project="my-project", region="us-central1)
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
