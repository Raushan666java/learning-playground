# Cloud Services Cheat Sheet for AI Engineers

> Quick reference for AWS, Azure, GCP services used in AI/ML jobs.

---

## Compute (VMs & Containers)

| Task | AWS | Azure | GCP |
|------|-----|-------|-----|
| Basic VM | EC2 t3.medium | B2s VM | e2-medium |
| GPU VM (training) | p3.2xlarge (V100) | NC6 (V100) | a2-highgpu-1g (A100) |
| GPU VM (inference) | g4dn.xlarge (T4) | NC4as T4 | g2-standard-4 (L4) |
| Managed Containers | ECS Fargate | Container Instances | Cloud Run |
| Kubernetes | EKS | AKS | GKE |
| Serverless Functions | Lambda | Functions | Cloud Functions |

**Cost comparison (GPU):**
| Instance | GPU | $/hr On-Demand | $/hr Spot |
|----------|-----|----------------|-----------|
| AWS g4dn.xlarge | T4 16GB | $0.53 | $0.16 |
| AWS p3.2xlarge | V100 16GB | $3.06 | $0.92 |
| AWS g5.xlarge | A10G 24GB | $1.01 | $0.30 |
| Azure NC6 | V100 16GB | $3.06 | $0.92 |
| GCP g2-standard-4 | L4 24GB | $0.70 | $0.21 |
| GCP a2-highgpu-1g | A100 40GB | $3.67 | $1.10 |

---

## Storage

| Type | AWS | Azure | GCP | Cost |
|------|-----|-------|-----|------|
| Object storage | S3 | Blob Storage | Cloud Storage | $0.02/GB/mo |
| File storage | EFS | Files | Filestore | $0.30/GB/mo |
| Block storage | EBS | Managed Disks | Persistent Disk | $0.10/GB/mo |
| Database | RDS | SQL Database | Cloud SQL | $50+/mo |
| NoSQL | DynamoDB | Cosmos DB | Firestore | $0.25/mo per 100K reads |
| Vector DB | OpenSearch | AI Search | AlloyDB | $100+/mo |

---

## AI/ML Specific Services

| Service | AWS | Azure | GCP |
|---------|-----|-------|-----|
| Managed ML Platform | SageMaker | Azure ML | Vertex AI |
| LLM API | Bedrock | Azure OpenAI | Vertex AI Gemini |
| Vision AI | Rekognition | Computer Vision | Vision AI |
| Speech AI | Transcribe | Speech Services | Speech-to-Text |
| NLP AI | Comprehend | Text Analytics | Natural Language |
| Translation | Translate | Translator | Translate |
| Document AI | Textract | Form Recognizer | Document AI |
| Chatbot | Lex | Bot Service | Dialogflow |

---

## Deployment Patterns

### Pattern 1: Simple (Startup)
```
FastAPI -> Cloud Run (GCP) / Lambda (AWS)
         + Cloud SQL / RDS
         + S3 / Cloud Storage
```
Cost: $20-50/month

### Pattern 2: Production (Scale)
```
FastAPI -> ECS Fargate / AKS
        + RDS / Cloud SQL
        + ElastiCache / Memorystore
        + CloudWatch / Monitor
        + ALB / Load Balancer
```
Cost: $200-500/month

### Pattern 3: AI-Heavy (GPU)
```
FastAPI -> g4dn.xlarge (inference)
        + p3.2xlarge (training, spot)
        + SageMaker / Vertex AI
        + S3 + OpenSearch
```
Cost: $500-2000/month

---

## CLI Commands Cheat Sheet

### AWS
```bash
# EC2
aws ec2 run-instances --image-id ami-xxx --instance-type t3.medium
aws ec2 describe-instances

# S3
aws s3 cp file.txt s3://my-bucket/
aws s3 sync ./data s3://my-bucket/data/

# ECR (Docker registry)
aws ecr get-login-password | docker login --username AWS --password-stdin 123456.dkr.ecr.us-east-1.amazonaws.com
docker push 123456.dkr.ecr.us-east-1.amazonaws.com/my-api:latest

# ECS (deploy)
aws ecs update-service --cluster my-cluster --service my-service --force-new-deployment
```

### Azure
```bash
# Create resource group
az group create --name myRG --location eastus

# Deploy container
az container create --resource-group myRG --name my-api --image my-api:latest --ports 8000

# App Service
az webapp create --resource-group myRG --plan myPlan --name my-api --deployment-container-image-name my-api:latest
```

### GCP
```bash
# Cloud Run (easiest)
gcloud run deploy my-api --image gcr.io/my-project/my-api --port 8000 --allow-unauthenticated

# GKE
gcloud container clusters create my-cluster
kubectl apply -f deployment.yaml

# Storage
gsutil cp file.txt gs://my-bucket/
gsutil -m cp -r ./data gs://my-bucket/data/
```

---

## Environment Variables Pattern

```python
import os

# Always use env vars, never hardcode
DATABASE_URL = os.getenv("DATABASE_URL")
API_KEY = os.getenv("API_KEY")
MODEL_PATH = os.getenv("MODEL_PATH", "./models/default")

# For local dev: use .env file + python-dotenv
from dotenv import load_dotenv
load_dotenv()
```

**Cloud secret managers:**
- AWS: Secrets Manager + boto3
- Azure: Key Vault + azure-identity
- GCP: Secret Manager + google-cloud-secret-manager

---

## Quick Cost Calculator

| Scenario | AWS | Azure | GCP |
|----------|-----|-------|-----|
| Small API (1K req/day) | $15-30/mo | $15-30/mo | $10-25/mo |
| Medium API (100K req/day) | $100-300/mo | $100-300/mo | $80-250/mo |
| GPU inference (T4) | $400/mo | $400/mo | $500/mo |
| GPU training (A100, spot) | $750/mo | $750/mo | $800/mo |

**Tip:** Start with GCP Cloud Run (cheapest, easiest). Move to AWS/Azure for enterprise features.
