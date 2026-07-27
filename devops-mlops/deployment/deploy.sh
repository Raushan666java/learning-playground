#!/usr/bin/env bash
# ============================================================
# deploy.sh — Deploy FastAPI app with Docker + cloud CLI
# Usage:
#   ./deploy.sh aws    — Build, push to ECR, deploy ECS
#   ./deploy.sh azure  — Build, push to ACR, deploy App Service
#   ./deploy.sh gcp    — Build, push to GCR, deploy Cloud Run
# ============================================================
set -euo pipefail

APP_NAME="ml-api"
REGION="${AWS_REGION:-us-east-1}"
IMAGE_TAG="latest"
PLATFORM="$1"

docker_build() {
  echo "==> Building Docker image: ${APP_NAME}:${IMAGE_TAG}"
  docker build -f placement/06-docker-k8s/practice/Dockerfile.python \
    -t "${APP_NAME}:${IMAGE_TAG}" .
}

# ─── AWS ECS (Fargate) ───────────────────────────────────
deploy_aws() {
  docker_build

  ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
  ECR_REPO="${ACCOUNT_ID}.dkr.ecr.${REGION}.amazonaws.com/${APP_NAME}"

  aws ecr get-login-password --region "${REGION}" \
    | docker login --username AWS --password-stdin "${ACCOUNT_ID}.dkr.ecr.${REGION}.amazonaws.com"

  docker tag "${APP_NAME}:${IMAGE_TAG}" "${ECR_REPO}:${IMAGE_TAG}"
  docker push "${ECR_REPO}:${IMAGE_TAG}"

  echo "==> Updating ECS service..."
  aws ecs update-service \
    --cluster "${APP_NAME}-cluster" \
    --service "${APP_NAME}-service" \
    --force-new-deployment \
    --region "${REGION}"

  echo "==> Waiting for deployment to stabilize..."
  aws ecs wait services-stable \
    --cluster "${APP_NAME}-cluster" \
    --services "${APP_NAME}-service" \
    --region "${REGION}"

  ALB_DNS=$(aws elbv2 describe-load-balancers \
    --names "${APP_NAME}-alb" \
    --query "LoadBalancers[0].DNSName" \
    --output text \
    --region "${REGION}")
  echo "✅ Deployed! ALB DNS: http://${ALB_DNS}"
}

# ─── Azure App Service ───────────────────────────────────
deploy_azure() {
  docker_build

  ACR_NAME="${APP_NAME}acr"
  ACR_IMAGE="${ACR_NAME}.azurecr.io/${APP_NAME}:${IMAGE_TAG}"

  az acr login --name "${ACR_NAME}"
  docker tag "${APP_NAME}:${IMAGE_TAG}" "${ACR_IMAGE}"
  docker push "${ACR_IMAGE}"

  az webapp config container set \
    --name "${APP_NAME}-app" \
    --resource-group "${APP_NAME}-rg" \
    --docker-custom-image-name "${ACR_IMAGE}" \
    --docker-registry-server-url "https://${ACR_NAME}.azurecr.io"

  az webapp restart --name "${APP_NAME}-app" --resource-group "${APP_NAME}-rg"

  URL="https://$(az webapp show --name ${APP_NAME}-app --resource-group ${APP_NAME}-rg --query defaultHostName --output tsv)"
  echo "✅ Deployed! URL: ${URL}"
}

# ─── GCP Cloud Run ───────────────────────────────────────
deploy_gcp() {
  docker_build

  PROJECT_ID=$(gcloud config get-value project)
  GCR_IMAGE="gcr.io/${PROJECT_ID}/${APP_NAME}:${IMAGE_TAG}"

  docker tag "${APP_NAME}:${IMAGE_TAG}" "${GCR_IMAGE}"
  docker push "${GCR_IMAGE}"

  gcloud run deploy "${APP_NAME}" \
    --image "${GCR_IMAGE}" \
    --platform managed \
    --region "${REGION}" \
    --allow-unauthenticated \
    --memory 1Gi \
    --cpu 1 \
    --concurrency 80 \
    --timeout 300

  URL=$(gcloud run services describe "${APP_NAME}" \
    --region "${REGION}" \
    --format 'value(status.url)')
  echo "✅ Deployed! URL: ${URL}"
}

# ─── Main ────────────────────────────────────────────────
case "${PLATFORM}" in
  aws)   deploy_aws ;;
  azure) deploy_azure ;;
  gcp)   deploy_gcp ;;
  *)
    echo "Usage: $0 {aws|azure|gcp}"
    exit 1
    ;;
esac
