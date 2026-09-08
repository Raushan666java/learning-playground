# MLOps & Production — Interview Q&A

## Q1: What is MLOps and how is it different from DevOps?
**A**: MLOps extends DevOps with ML-specific concerns: experiment tracking, feature stores, model versioning, data/model drift detection, and model serving. DevOps focuses on code deployment; MLOps adds data pipeline management, model lifecycle governance, and continuous training loops.

## Q2: How does MLflow help with experiment tracking?
**A**: MLflow Tracking logs parameters, metrics, artifacts, and source code for each run. Its UI lets you compare runs, pick the best model, and register it in the Model Registry. Supports auto-logging for popular frameworks (PyTorch, TensorFlow, scikit-learn). Integrates with any language via its REST API.

```python
import mlflow
mlflow.set_experiment("my-experiment")
with mlflow.start_run():
    mlflow.log_param("lr", 0.001)
    mlflow.log_metric("accuracy", 0.95)
    mlflow.pytorch.log_model(model, "model")
```

## Q3: What is CI/CD for ML pipelines?
**A**: CI: validate data schemas, run data tests, train on a small sample, check eval metrics pass threshold. CD: deploy model to staging, run integration tests, then roll out to production with gradual traffic shift. Tools: GitHub Actions, Jenkins, Argo Workflows, Kubeflow Pipelines.

## Q4: How do you detect model drift in production?
**A**: Data drift: input distribution changes (use KL divergence, PSI, KS test). Concept drift: relationship between input and target changes (monitor prediction distribution vs actuals). Set alert thresholds and automate retraining triggers. Tools: Evidently AI, NannyML, Whylabs.

## Q5: What is the difference between batch serving and real-time serving?
**A**: Batch: precompute predictions on a schedule (hourly/daily), store results, serve from a database. Real-time: respond to each request with sub-second latency using REST/gRPC endpoints. Batch is cheaper and simpler; real-time is needed for interactive apps and low-latency requirements.

## Q6: How do you version models and datasets?
**A**: Use MLflow Model Registry or DVC for data/model versioning. Tag models as Staging, Production, or Archived. Store dataset snapshots with content hash and timestamp. Always link model version to training data version and code commit for full reproducibility.

## Q7: What is a feature store and why do you need one?
**A**: A centralized repository for ML features that ensures training and serving use identical feature computations. Supports point-in-time correct historical lookups to prevent data leakage. Tools: Feast (open-source), Tecton, SageMaker Feature Store. Critical for consistency between offline training and online inference.

## Q8: How do you handle model serving at scale?
**A**: Use model serving frameworks (Triton, BentoML, Seldon, TFServing) with auto-scaling (Kubernetes HPA). Batch inference requests for GPU efficiency. Cache frequent predictions. Use ONNX or TensorRT for optimization. Monitor latency p99, throughput, and GPU utilization. Scale replicas based on queue depth.

## Q9: What testing strategies apply to ML pipelines?
**A**: Data tests (schema validation, null checks, distribution checks), model tests (accuracy on slices, fairness metrics, robustness), integration tests (pipeline end-to-end), shadow deployment (serve new model alongside current, compare outputs without affecting users). Add canary testing for gradual rollout.

## Q10: What is a model registry?
**A**: Central place to manage model lifecycle: versioning, metadata, stage transitions (Development, Staging, Production, Archived), and deployment history. MLflow Model Registry is the most common. Enables governance: who approved deployment, what metrics it achieved, what data it was trained on.

## Q11: What is a training pipeline vs a serving pipeline?
**A**: A training pipeline handles data ingestion, preprocessing, feature engineering, model training, evaluation, and model registration. A serving pipeline handles model loading, request preprocessing, inference, postprocessing, and response delivery. They are decoupled: training produces artifacts, serving consumes them. Retraining is triggered by drift or schedule.

## Q12: How do you implement experiment tracking with Weights & Biases?
**A**: W&B logs hyperparameters, metrics, gradients, and model artifacts to the cloud. Compare runs visually, sweep hyperparameters automatically, and track GPU utilization. Wrap training in `wandb.init()` and call `wandb.log()` per step. Integrates with PyTorch, TensorFlow, Hugging Face, and Lightning.

## Q13: What is blue-green deployment for models?
**A**: Maintain two identical environments (blue and current, green and new). Deploy the new model to the green environment, test it, then switch traffic from blue to green atomically. If issues arise, switch back instantly. Zero downtime, instant rollback. Works well for LLM endpoints with separate model servers.

## Q14: What is canary deployment for ML models?
**A**: Route a small percentage of traffic (e.g., 5%) to the new model while the rest goes to the current model. Monitor metrics (latency, error rate, quality scores) on the canary. Gradually increase traffic if healthy. Roll back if metrics degrade. Provides real-world validation with minimal blast radius.

## Q15: How do you implement retraining triggers?
**A**: Monitor data drift (PSI > threshold), prediction drift (distribution shift), and model performance (accuracy drops below baseline). When any trigger fires, automatically kick off a retraining pipeline. Use Airflow, Prefect, or Kubeflow for orchestration. Always validate the retrained model against the current production model before promoting.

## Q16: What is a data pipeline in MLOps?
**A**: Orchestrated steps that ingest raw data, clean it, transform features, split into train/validation/test, and store in a feature store. Tools: Apache Airflow, Prefect, dbt, Kubeflow Pipelines. Data pipelines must be versioned, tested, and monitored just like code pipelines. Data quality failures should block downstream training.

## Q17: How do you ensure reproducibility in ML experiments?
**A**: Pin all dependencies (requirements.txt, Docker images). Seed random number generators. Log the full code commit hash with each run. Version datasets with content hashes. Use deterministic data loading (fixed splits, no random augmentation without seeds). Store configs as artifacts alongside experiments.

## Q18: How do you do A/B testing for ML models?
**A**: Serve model A to 50% of users and model B to 50%. Compare downstream metrics (user engagement, conversion, latency). Use statistical tests (t-test, chi-squared) to determine significance. Run for sufficient duration to account for variance. Tools: LaunchDarkly, custom traffic splitters, or Kubernetes-based routing.

## Q19: What is model governance and why does it matter?
**A**: Model governance tracks who trained, evaluated, approved, and deployed each model version. It includes audit trails, approval workflows, compliance checks (fairness, bias), and documentation of training data lineage. Required in regulated industries (finance, healthcare). Tools: MLflow, SageMaker Model Registry, custom dashboards.

## Q20: How do you handle latency and throughput for model serving?
**A**: Optimize with model quantization (INT8/INT4), ONNX conversion, and TensorRT compilation. Batch multiple requests for GPU efficiency. Use request queuing and auto-scaling. Set latency SLAs (e.g., p99 < 200ms). Use dedicated GPU instances for latency-sensitive workloads and CPU instances for batch jobs.

## Q21: What are feedback loops in ML production?
**A**: Feedback loops occur when a model's predictions influence the data it is later trained on. If a recommendation model only shows certain items, it only gets feedback on those items, reinforcing bias. Mitigation: randomize some traffic for exploration, log all predictions (not just clicked ones), and monitor for distribution narrowing.

## Q22: What is shadow deployment for ML models?
**A**: Deploy the new model alongside the current model, sending real traffic to both. The new model's predictions are logged but not served to users. Compare outputs to detect discrepancies. Useful for validating a new model without any user-facing risk. Higher infrastructure cost (double the compute) but zero risk.

## Q23: How do you monitor ML models in production?
**A**: Track prediction latency, throughput, error rates, input feature distributions, prediction distributions, and business metrics. Set up dashboards and alerts for anomalies. Log sample predictions for periodic human review. Use tools like Prometheus + Grafana, Datadog, or Whylabs. Monitor for both technical and quality degradation.

## Q24: What is feature drift and how does it differ from concept drift?
**A**: Feature drift (data drift) means the input data distribution changes (e.g., new device types in user data). Concept drift means the relationship between inputs and target changes (e.g., what constitutes "spam" evolves). Feature drift may or may not affect model performance; concept drift always does. Monitor both with statistical tests.

## Q25: How do you design an end-to-end MLOps pipeline?
**A**: (1) Data ingestion and validation. (2) Feature engineering with a feature store. (3) Experiment tracking (MLflow/W&B). (4) Training with versioned data and code. (5) Automated evaluation with quality gates. (6) Model registry with stage transitions. (7) CI/CD deployment (canary/blue-green). (8) Production monitoring with drift detection. (9) Automated retraining triggers. Each stage feeds back into the next in a continuous loop.

---

## Common Mistakes

- Skipping experiment tracking — without logs you cannot reproduce or compare model versions
- Deploying without a canary or shadow phase — always validate new models with real traffic before full rollout
- Ignoring data drift monitoring — models degrade silently without input distribution tracking
- Not versioning datasets — if you cannot reproduce the training data, you cannot reproduce the model
- Treating ML deployment as a one-time event — ML requires continuous monitoring and retraining loops
- Skipping data validation in CI — garbage data in produces garbage models out; validate schemas and distributions
- Not linking model version to code commit — you must know exactly what code produced each model
- Over-engineering the pipeline early — start with MLflow + simple scripts, add complexity only when needed
- Forgetting GPU cost monitoring — serving costs can spiral without utilization tracking and right-sizing
- Not having rollback procedures — always maintain the ability to revert to the previous model version instantly

---

## Chapter Quiz (5 MCQ)

**Q1: What is the primary purpose of a feature store?**
A. Store trained model weights
B. Ensure training and serving use identical feature computations
C. Replace the need for a database
D. Store raw unprocessed data

**Answer: B**

**Q2: What is the difference between canary and blue-green deployment?**
A. They are the same thing
B. Canary gradually shifts traffic; blue-green switches atomically
C. Blue-green uses more servers than canary
D. Canary only works for batch models

**Answer: B**

**Q3: What does data drift detection monitor?**
A. Changes in model accuracy over time
B. Changes in the input data distribution
C. Changes in GPU utilization
D. Changes in API response format

**Answer: B**

**Q4: Why is reproducibility important in ML?**
A. To make training faster
B. To ensure experiments can be repeated with identical results
C. To reduce model size
D. To improve inference latency

**Answer: B**

**Q5: What triggers an automatic retraining pipeline?**
A. A new commit to the repository
B. Data drift, concept drift, or performance degradation exceeding thresholds
C. A scheduled cron job regardless of model health
D. User complaints only

**Answer: B**

---

## Next

- [15-eval/interview/qa.md](../15-eval/interview/qa.md) — Evaluation and observability
- [17-security/interview/qa.md](../17-security/interview/qa.md) — Security and governance
- [14-fine-tuning/interview/qa.md](../14-fine-tuning/interview/qa.md) — Fine-tuning pipelines
- [13-agents/interview/qa.md](../13-agents/interview/qa.md) — Agent deployment and serving
- [18-multimodal/interview/qa.md](../18-multimodal/interview/qa.md) — Multimodal model deployment
