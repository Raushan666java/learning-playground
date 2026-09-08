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
```
