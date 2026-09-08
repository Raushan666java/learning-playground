# AWS Fundamentals

---

## Learning Objectives
- Understand AWS core services
- Learn EC2, S3, RDS, Lambda
- Master IAM and security
- Deploy ML models to AWS

---

## AWS Core Services

```
Compute:      EC2, Lambda, ECS
Storage:      S3, EBS, EFS
Database:     RDS, DynamoDB, ElastiCache
ML:           SageMaker, Bedrock
Security:     IAM, KMS, WAF
Networking:   VPC, CloudFront, Route53
```

---

## 1. EC2 (Elastic Compute Cloud)

### What is EC2?
```
Virtual machines in the cloud

Use: Run applications, ML models, APIs
```

### Key Concepts
```
Instance Type: CPU, Memory, GPU
AMI: Operating system image
Security Group: Firewall rules
Key Pair: SSH access
Elastic IP: Static IP address
```

### Launch EC2 Instance
```bash
# AWS CLI
aws ec2 run-instances \
  --image-id ami-0c55b159cbfafe1f0 \
  --instance-type t2.micro \
  --key-name my-key \
  --security-group-ids sg-12345678 \
  --count 1
```

### Instance Types for ML
```
t2.micro:    Free tier (testing)
m5.large:    General purpose
p3.2xlarge:  GPU (V100) - Deep Learning
g4dn.xlarge: GPU (T4) - Inference
inf1.xlarge: Inferentia - AWS ML chip
```

---

## 2. S3 (Simple Storage Service)

### What is S3?
```
Object storage in the cloud

Use: Store datasets, models, backups
```

### Key Concepts
```
Bucket: Container for objects
Object: File + metadata
Region: Geographic location
Storage Class: Standard, IA, Glacier
```

### S3 Commands
```bash
# Create bucket
aws s3 mb s3://my-bucket

# Upload file
aws s3 cp model.pkl s3://my-bucket/models/

# Download file
aws s3 cp s3://my-bucket/data.csv .

# List objects
aws s3 ls s3://my-bucket/
```

### S3 for ML
```
- Store training datasets
- Store model artifacts
- Store logs
- Static website hosting
```

---

## 3. RDS (Relational Database Service)

### What is RDS?
```
Managed relational database

Use: Store application data
```

### Supported Databases
```
MySQL
PostgreSQL
MariaDB
Oracle
SQL Server
```

### Create RDS Instance
```bash
aws rds create-db-instance \
  --db-instance-identifier mydb \
  --db-instance-class db.t2.micro \
  --engine mysql \
  --master-username admin \
  --master-user-password password123 \
  --allocated-storage 20
```

---

## 4. Lambda (Serverless)

### What is Lambda?
```
Run code without servers

Use: APIs, data processing, ML inference
```

### Lambda Function
```python
import json
import boto3

def lambda_handler(event, context):
    # Parse request
    body = json.loads(event['body'])
    
    # Process data
    result = process_data(body)
    
    # Return response
    return {
        'statusCode': 200,
        'body': json.dumps(result)
    }

def process_data(data):
    # Your logic here
    return {"result": "processed"}
```

### Lambda for ML
```
- Real-time inference
- Data preprocessing
- API endpoints
- Event-driven ML
```

---

## 5. IAM (Identity and Access Management)

### What is IAM?
```
Control who has access to what

Use: Security, permissions
```

### IAM Concepts
```
User: Individual account
Group: Collection of users
Role: Set of permissions
Policy: JSON document with permissions
```

### IAM Policy Example
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "s3:GetObject",
        "s3:PutObject"
      ],
      "Resource": "arn:aws:s3:::my-bucket/*"
    }
  ]
}
```

---

## 6. SageMaker (ML Service)

### What is SageMaker?
```
Fully managed ML platform

Use: Train, deploy, monitor ML models
```

### SageMaker Features
```
- Jupyter notebooks
- Training jobs
- Model hosting
- A/B testing
- Model monitoring
```

### Deploy Model to SageMaker
```python
import boto3

sagemaker = boto3.client('sagemaker')

# Create model
sagemaker.create_model(
    ModelName='my-model',
    PrimaryContainer={
        'Image': '763104351884.dkr.ecr.us-east-1.amazonaws.com/pytorch-inference:1.12',
        'ModelDataUrl': 's3://my-bucket/model.tar.gz'
    },
    ExecutionRoleArn='arn:aws:iam::123456789:role/SageMakerRole'
)
```

---

## AWS CLI Setup

### Install AWS CLI
```bash
# Windows
msiexec.exe /i https://awscli.amazonaws.com/AWSCLIV2.msi

# Mac
brew install awscli
```

### Configure AWS CLI
```bash
aws configure
# AWS Access Key ID: AKIAIOSFODNN7EXAMPLE
# AWS Secret Access Key: wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY
# Default region name: us-east-1
# Default output format: json
```

---

## Interview Questions

### Q1: EC2 vs Lambda?
**Answer:** EC2: Long-running, full control. Lambda: Short tasks, serverless, auto-scale.

### Q2: S3 vs EBS?
**Answer:** S3: Object storage, internet accessible. EBS: Block storage, attached to EC2.

### Q3: How to deploy ML model to AWS?
**Answer:** Use SageMaker for managed deployment, or EC2 + Docker for custom deployment.

### Q4: What is IAM role?
**Answer:** Set of permissions that can be assumed by users or services.

### Q5: How to secure S3 bucket?
**Answer:** Use bucket policies, enable encryption, block public access, use IAM roles.

### Q6: What is the difference between EC2 and ECS/EKS?
**Answer:** EC2 = raw VMs you manage. ECS is AWS's container orchestration (simpler). EKS is managed Kubernetes. For containerized ML apps, ECS/EKS are more portable than raw EC2.

### Q7: What is SageMaker used for?
**Answer:** Managed end-to-end ML: train, tune, deploy, monitor. Handles infrastructure so you focus on models. Supports built-in algorithms, custom containers, and auto-scaling endpoints.

### Q8: What are the steps to deploy an ML model on AWS?
**Answer:** 1) Train (locally/SageMaker) → 2) Save model artifacts + container image to S3/ECR → 3) Create SageMaker model → 4) Deploy an EndpointConfig → 5) Create endpoint (auto-scales) → 6) Invoke via API. Or simpler: wrap model in FastAPI + Docker, run on EC2/ECS behind a load balancer.

### Q9: What is serverless and when would you use Lambda?
**Answer:** Lambda runs code on-demand without managing servers; you pay per invocation/memory-time. Use for lightweight, infrequent or event-driven tasks (webhooks, API backends, image resize). Not ideal for long-running or GPU-heavy inference (limited to 15 min, no GPU).

### Q10: How do you store large ML model weights / datasets?
**Answer:** S3 (object storage, versioned, lifecycle rules). Use EFS for shared file access across instances if needed.

### Q11: What is IAM, and how should you grant permissions?
**Answer:** IAM = Identity and Access Management. Grant the least privilege: attach policies to roles/groups, avoid root keys, use temporary credentials. Assume roles for cross-service access.

### Q12: How do you make a service highly available in AWS?
**Answer:** Multi-AZ deployment (EC2 auto-scaling across AZs), RDS Multi-AZ, S3 built-in 11 9s durability, ALB + health checks, CloudWatch alarms + auto-recovery.

### Q13: What is CloudWatch?
**Answer:** AWS monitoring service for logs, metrics, alarms. Use it to monitor model endpoints (latency, error rates, invocations).

### Q14: Differences between S3 storage classes?
**Answer:** Standard (frequent), Standard-IA / Glacier (infrequent/cold storage, cheaper). Use lifecycle policies to transition old data.

### Q15: What is the shared responsibility model?
**Answer:** AWS secures the infrastructure (underlying hardware, network); you secure your data, config, IAM, and application. Understand this for security interviews.

---

## Common Mistakes to Avoid

```
❌ Mistake 1: Using root account access keys — never; use IAM roles
❌ Mistake 2: Leaving S3 buckets public — always block public access
❌ Mistake 3: Hardcoding credentials in code — use IAM roles / Secrets Manager
❌ Mistake 4: Running GPU inference on Lambda — not supported; use SageMaker/EC2
❌ Mistake 5: No auto-scaling on endpoints → downtime during spikes
❌ Mistake 6: Not enabling encryption (SSE-S3, KMS) for data at rest
❌ Mistake 7: Putting stateful data in EC2 instance storage (lost on stop)
```

---

## AI/ML Service Map (Cheat Sheet)

```
ML/Inference:
- SageMaker        → train/deploy models
- SageMaker JumpStart → pre-trained models
- Bedrock          → foundation models (LLMs) as APIs

Storage/Compute:
- S3               → model weights, datasets
- EC2 (GPU g4/g5)  → custom GPU inference
- ECR (container)  → model container registry

Data:
- RDS              → relational SQL
- DynamoDB         → NoSQL
- Glue/Athena      → ETL/query data lake

MLOps:
- Step Functions   → orchestration
- CloudWatch       → monitoring/logs
- EventBridge      → event triggers
- IAM              → access control
```

---

## Interview Questions (AWS for AI Engineer)

### Q16: Name AWS services you'd use for an end-to-end ML pipeline
**Answer:** S3 (data) → SageMaker (train/tune/deploy) → API Gateway + Lambda (serverless endpoint) or SageMaker endpoint → CloudWatch (monitor) → Step Functions (orchestrate). Optionally Bedrock for LLM APIs.

### Q17: SageMaker vs EKS for model serving?
**Answer:** SageMaker = fully managed, less control, faster to stand up. EKS = you manage Kubernetes, more control/flexibility, better for complex production Kubernetes-based ML platforms at scale.

### Q18: How do you choose between Lambda and EC2 for an ML API?
**Answer:** Lambda for lightweight, infrequent, event-driven, sub-15-min jobs (no GPU). EC2/ECS/SageMaker for heavy, GPU-based, high-throughput real-time inference.

### Q19: What is auto-scaling and how does it help ML endpoints?
**Answer:** Automatically adds/removes instances based on metrics (CPU, queue length, requests). Ensures the endpoint handles traffic spikes while minimizing idle cost.

### Q20: How would you secure an ML API endpoint?
**Answer:** IAM/cognito auth, API Gateway with API keys, HTTPS (TLS), WAF, throttling, network isolation (VPC), audit logs via CloudTrail.

---

## Summary

```
Service         Purpose
──────────────────────────────
EC2             Virtual machines
S3              Object storage
RDS             Managed database
Lambda          Serverless compute
IAM             Access control
SageMaker       ML platform
ECS/EKS         Container orchestration
CloudWatch      Monitoring/logs

Key for AI Engineer:
- SageMaker for managed ML deployment
- S3 for storing models + datasets
- IAM least-privilege is non-negotiable
- Know Lambda vs EC2 trade-offs for serving
```
