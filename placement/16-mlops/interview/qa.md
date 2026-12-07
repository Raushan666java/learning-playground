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

## Q26: What is a model registry lifecycle and why do stage transitions matter?
**A**: The lifecycle moves a model through stages: Development, Staging, Production, and Archived. Stage transitions map to decisions and gates. A model cannot go directly from Development to Production without being validated. The registry records who made each transition, when, and with what evidence (metrics, approval). This gives governance and rollback: if a production model regresses, you can reassign the previous archived version to Production.

```yaml
# Example MLflow model registry transition workflow
model:
  name: churn-predictor
  stages:
    - Development      # registered after training
    - Staging          # after passing eval gate (AUC >= 0.82)
    - Production       # after canary passes 48h of traffic
    - Archived         # replaced by a newer model
```

## Q27: What is the difference between offline and online feature computation?
**A**: Offline features are computed for training and batch scoring using the full historical dataset, and stored in the feature store with point-in-time correctness. Online features are computed at request time with sub-second latency and stored in a fast key-value store (Redis, DynamoDB). Training uses offline features, serving uses online features, and the feature store guarantees both produce identical values for the same entity and timestamp. The hardest bug in MLOps is a mismatch between training-time and serving-time features (training-serving skew).

## Q28: How do you handle training-serving skew?
**A**: Training-serving skew happens when the model sees different feature distributions or transformations at serving than at training. Mitigation: use a shared feature store so both paths read the same logic, log the raw inputs at serving and compare their distribution to training data, freeze feature transformers and ship them as versioned artifacts with the model, and run shadow serving that scores real production inputs through the training-time preprocessing to catch drift early.

## Q29: What is data versioning and why is it harder than code versioning?
**A**: Code versioning captures exact text changes, while data versioning must capture the actual bytes and provenance of large datasets. Tools like DVC store pointers (content hashes) to data in Git instead of the data itself, then stage large blobs in remote storage. Data versioning is harder because data can be gigabytes to terabytes, one file change invalidates reproducibility, and you must also track which preprocessing and split was applied. Workspaces must link model, code, and data versions into one reproducible unit.

## Q30: How do you monitor a production model when ground truth is delayed (lazy labels)?
**A**: With hidden or delayed labels you cannot compute accuracy directly. Options: use proxy metrics (heuristics that approximate correctness), estimate performance with confidence calibration, use a small human-labeled sample to monitor drift, compute statistical tests on prediction distributions, and use tools like NannyML that estimate performance without labels. The strategy depends on how label delay compares to your decision cycle, and you must document the assumptions of each proxy signal.

## Q31: What is the difference between a data pipeline and an ML pipeline?
**A**: A data pipeline moves and transforms raw data into a usable form (ingestion, cleaning, joins, aggregation) and typically uses tools like Airflow, Prefect, Kafka, and dbt. An ML pipeline additionally includes feature engineering, model training, evaluation, validation gates, and model registration, and uses tools like Kubeflow Pipelines or ZenML. ML pipelines are heavier: they produce trainable/trained artifacts, need experiment tracking, and must version data, code, and model together, whereas a data pipeline just produces tables/files.

## Q32: How do you implement CI/CD for models with data as a key input?
**A**: Add data to the CI/CD pipeline: cable contracts (schema definition), data version locks (training on a pinned dataset version), differential tests (compare new data stats against baseline), and data drift checks in the CD stage. CI validates data and code, training, and eval gates; CD handles model deployment. Treat data as a first-class artifact, not an afterthought, and gate deployments on both code and data health.

## Q33: What is model quantization and when would you apply it to serving?
**A**: Quantization reduces model precision (from FP32 to INT8 or INT4), shrinking memory and speeding inference at a small accuracy cost. Apply it after training, via post-training quantization (PTQ) or quantization-aware training (QAT). Use INT8 for latency-sensitive CPU or edge deployments, INT4/FP8 for large LLMs on GPUs. Always evaluate the quantized model against the FP32 baseline on a validation set before shipping, because accuracy loss varies by task and model.

## Q34: What is a model card and why is it part of responsible MLOps?
**A**: A model card is a standardized document describing a model: its intended use, training data, evaluation results, limitations, biases, and operational details. It makes a model auditable and understandable to other engineers, product teams, and regulators. In production, a model card should record the lifecycle decisions (data version, eval metrics, drift thresholds, retraining policy) so anyone can review why the model behaves as it does. It is a governance artifact as much as a technical one.

## Q35: How do you quantify the business impact of an ML model in production?
**A**: Link model metrics to business outcomes. Start with the metric the model optimizes (accuracy, F1), then translate to business terms: increased conversion, reduced cost, saved hours. Track a business KPI before and after deployment and attribute the change to the model with a control group or phased rollout. Report both the direct metric and the business value, and keep monitoring them together because a model can improve its metric while hurting the business KPI.

## Worked Example: A CI/CD gating pipeline for a regression model

```yaml
# GitHub Actions example: train + gate + register
name: ml-ci
on: [push]
jobs:
  validate-and-train:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Validate data schema
        run: great_expectations checkpoint run data_quality
      - name: Train on pinned data version
        run: dvc repro train --data-version v2026-06-01
      - name: Evaluate against gate
        run: python evaluate.py --min-mae 3.5 --min-r2 0.80
  register:
    needs: validate-and-train
    steps:
      - name: Register if gate passes
        run: mlflow models register --stage Staging
```

## Worked Example: Point-in-time correct feature retrieval (avoiding leakage)

```python
from feast import FeatureStore
store = FeatureStore(repo_path=".")
training_df = store.get_historical_features(
    entity_df=logs[["user_id", "event_timestamp"]],
    features=["user:avg_session_min:7d", "user:purchase_count:30d"],
).to_df()
```

This returns each feature exactly as it was at the event timestamp, preventing the model from seeing future data during training.

## Worked Example: Batch versus streaming serving decision table

| Requirement | Batch serving | Real-time serving |
|-------------|---------------|-------------------|
| Latency target | minutes to hours | sub-second |
| Compute cost | low (off-peak) | higher (always on) |
| Use case | daily recommendations, reports | chat, fraud blocks |
| Stack | scheduled job + DB | REST/gRPC + autoscaling |
| Retraining coupling | offline schedule | drift-triggered |

## Q36: What is the difference between horizontal and vertical scaling for model serving?
**A**: Horizontal scaling adds more replicas behind a load balancer to handle more
concurrent requests; it is the primary approach for stateless HTTP/gRPC inference and
is what Kubernetes HPA automates. Vertical scaling adds more resources (GPU, memory,
CPU) to a single instance, useful when a single request needs a large model or context
and does not split across replicas. Use horizontal for QPS growth, vertical for
model-size or single-request limits, and batch for GPU-bound throughput. Each has
different cost and availability tradeoffs.

## Q37: What is an inference server and how does Triton or TFServing help?
**A**: An inference server is a dedicated runtime that loads model(s) and serves
predictions at scale, handling batching, concurrency, model versioning, dynamic
loading, and GPU scheduling. Triton Inference Server (NVIDIA) supports multiple
frameworks and model formats (TensorRT, ONNX, PyTorch) in one process, with dynamic
batching and model ensembles; TFServing is TensorFlow-specific. They decouple serving
from training code, standardize the API, and improve GPU utilization via batching and
multi-model loading, which is why they underpin most production inference fleets.

## Q38: How do you do model compression beyond quantization?
**A**: Compression reduces model size/latency. Pruning removes redundant weights or
channels (structured pruning keeps hardware-friendly shapes); distillation trains a
smaller student model to mimic a larger teacher's outputs; quantization reduces
numeric precision; and low-rank factorization approximates weight matrices. Combine
techniques (prune then quantize) for larger gains, and always measure the accuracy-latency
tradeoff against the baseline. For LLMs, 4-bit/8-bit quantization and structured
pruning are standard, and distillation is common for edge deployment.

## Q39: What is the role of a serving mesh or gateway in MLOps?
**A**: A gateway or serving mesh (nginx, Envoy/Istio, KServe, Seldon) sits in front of
model endpoints to handle traffic routing, A/B and canary splits, rate limiting,
authentication, retries, and observability at the network layer. It enables safe
rollouts (route X% to a new model), provides a single entry point, and gives you
request-level telemetry decoupled from the model code. This is how you operationalize
"deployment strategy" without writing routing logic into each service.

## Q40: How do you handle cold starts and model loading latency?
**A**: Model loading (reading weights into GPU memory) can take seconds. Mitigations:
keep a warm pool of ready replicas (min replicas always running), pre-load the model at
container start before serving traffic, use serverless inference carefully since cold
starts are expensive, cache the loaded model in memory across requests, and share a
loaded model across replicas or use model streaming from a shared cache. For autoscaling
spikes, overscale slightly ahead of demand or use a buffer of warm pods.

## Q41: What is differential privacy and when would you use it in MLOps?
**A**: Differential privacy adds calibrated noise to data, gradients, or outputs so an
attacker cannot infer whether any single individual was in the training set, bounding
privacy leakage. Use it when protecting sensitive training data (health, finance) or
when models could memorize PII. The tradeoff is a privacy-utility loss: more privacy
means lower utility. In MLOps, apply it with a chosen epsilon budget, document the
tradeoff, and combine with data minimization, since it is not a free and universal
solution.

## Q42: How do you review or approve model deployments in a team (governance workflow)?
**A**: Institutionalize a gated approval flow: the model author registers the model and
a candidate with metrics and a model card, an automated gate checks eval thresholds and
data version, a reviewer (senior engineer or ML lead) checks the model card, risks, and
monitoring plan, signs off, and then the deploy runs via canary with rollback. Record
who approved, which metrics passed, and the data/code versions in the registry. This
model card plus registry audit trail satisfies both engineering standards and
regulatory/compliance needs.

## Q43: How do you design alerting to avoid alert fatigue in model monitoring?
**A**: Reduce alert fatigue by alerting on degradation that requires action, not every
threshold crossing. Use tiered alerts: warning (drift trend starting) vs critical
(sla breach, model down), set thresholds with enough history to avoid noise, aggregate
related signals, and require confirmation across multiple observations or a short
window before firing. Route alerts to the right owner and include a runbook link. The
goal is that every alert is real and actionable, so engineers trust and act on them.

## Q44: How do you measure and report the value of an MLOps platform to leadership?
**A**: Report in outcomes, not tooling: model deployment frequency and lead time,
uptime and rollback rate, the cost per prediction over time, the number of model
versions in production, and importantly the business metric tied to the deployed models.
Translate infrastructure into product terms: "our CI/CD cut deployment time from 3 days
to 4 hours, and drift monitoring prevented a $50K/month revenue degradation." Tie every
MLOps capability to a business outcome so leadership can see the ROI.

## Q45: What are the biggest challenges going from notebooks to production ML and how do you overcome them?
**A**: The core challenges: hidden state in notebooks (unreproducible), training-serving
skew, no monitoring, manual handoffs, and environment drift. Overcome by moving to
modular, versioned code and pipelines, using a feature store and shared preprocessing,
adopting experiment tracking and a model registry, adding drift and alert monitoring,
and automating deployment via CI/CD. Treat the "notebook to production" gap as a system
design problem: every manual step is a risk you replace with a tested, versioned,
observable stage.

## Worked Example: An MLOps KPI dashboard

| KPI | Current | Trend |
|-----|---------|-------|
| Deployment frequency | 5/week | improving |
| Lead time to change | 4 hours | improving |
| Change failure rate | 3% | stable |
| Model uptime | 99.9% | stable |
| Cost per 1000 predictions | $0.42 | flat |
| Data drift alerts (real) | 2/quarter | actionable |

## Worked Example: Gradient-free drift monitoring pseudo-code

```python
from evidently import ColumnDriftMetric
psi, threshold = psi_drift(reference_dist, current_dist)
if psi > 0.2:
    trigger_retraining("feature: session_duration drifted")
alerts, none = evaluate_reference_window(reference, window=7)
```

## Q46: What is the difference between MLOps and LLMOps?
**A**: MLOps focuses on the lifecycle of predictive models: feature stores, training,
serving, drift, and retraining. LLMOps (or GenAI Ops) extends and adapts this for LLMs:
prompt/context management and versioning, retrieval (RAG) pipelines, token and cost
governance, guardrail deployment, evaluation of generated text (which lacks a single
ground-truth metric), model serving at scale with KV-cache-aware engines, and drift on
user behavior rather than just input features. Much of traditional MLOps carries over,
but LLMOps adds prompt evaluation, safety, and per-generation cost as first-class concerns.

## Q47: How do you evaluate an LLM in production when there is no single accuracy number?
**A**: Use a composite eval: task-specific metrics (exact match, F1, semantic similarity,
retrieval recall), LLM-as-judge with a rubric and a small human-validated set, and
behavioral checks (groundedness, refusal quality, format compliance, latency, cost per
task). Track these in a regression suite for every prompt and model change. Because
generation is open-ended, you need judgment, not one number, and you must keep the
judge calibrated with periodic human review. Production quality for LLMs is a moving,
multi-signal target.

## Q48: What is a golden dataset and why is it essential for model and pipeline monitoring?
**A**: A golden dataset is a small, high-quality, labeled set used to validate model and
pipeline behavior repeatedly: run new model or prompt versions against it to detect
regressions before deploy, and periodically re-check live traffic against it to catch
silent degradation. It should sample the real production distribution, cover edge cases,
and be carefully curated. Guard it from leakage into training, and refresh it as the
domain evolves. A golden dataset turns vague "is the model still good?" into a concrete
pass/fail check.

## Q49: How do you handle data pipeline failures and ensure data quality gates?
**A**: Build quality gates into the pipeline: schema validation, expectations (Great
Expectations), distribution checks, and null/cardinality tests, with failures that block
downstream training. Add retries with backoff for transient failures, and a dead-letter
queue for bad records. Alert on freshness (is data arriving on time) and volume (is the
count within expected range). Treat data as a first-class citizen: pipeline health and
data quality are monitored and alert just like model drift, because bad data silently
poisons models.

## Q50: What is the relationship between a feature store and data versioning?
**A**: A feature store centralizes feature computation and serves both training and
inference, while data versioning captures the exact data and feature states used at any
time. The two connect: the feature store must record which raw data version produced
each feature snapshot, so a retrained model can be traced back to the exact features and
raw inputs. Point-in-time feature retrieval depends on knowing the data version boundary.
Together they give you end-to-end lineage from raw bytes to deployed model, which is the
foundation of reproducibility and audit.

## Worked Example: An LLM eval regression matrix

| Check | Method | Threshold |
|-------|--------|-----------|
| Groundedness | citations / judge | >= 0.9 of claims cited |
| Format compliance | schema check | 100% valid |
| Refusal quality | judge | no unsafe content |
| Latency p95 | measured | < 2s |
| Cost per task | measured | < $0.02 |

## Q51: How do you detect and fix training-serving skew in an LLM or agent deployment?
**A**: Detect by logging the actual inputs at serving and comparing their distribution
and processing to the training-time batch, plus auditing that prompts, tools, and
retrieval behave the same. Fix by sharing preprocessing and prompt-construction code
between training and serving (a shared library), versioning prompts and tools with the
model, and running shadow or canary passes that score live inputs through the training
path. Tools and retrieved context are prime skew sources in agents, so freeze and version
them alongside the model rather than letting them drift independently.

## Q52: How do you evaluate a batch serving job's quality without user feedback?
**A**: Use offline backtesting on held-out recent data with the labels you do have,
sample a human-labeled subset for spot checks, and compare prediction distributions to a
trusted baseline. Track the downstream decision quality even when no direct feedback
exists, using proxy metrics correlated with success. Because batch results are applied
later, an automated regression on the golden dataset plus drift checks on inputs gives
early warning before the batch output is consumed. Combine offline validation, sampling,
and proxy signals since you lack immediate per-prediction feedback.

## Worked Example: Provenance chain for a full reproduction

```text
raw_data v2026-06-01 (hash) -> features v12 (feature store)
-> train on code commit a3f9c -> model run 42
-> registered Staging (AUC 0.83) -> deployed Production 2026-06-10
-> monitoring: psi < 0.2, recall tracked
```

Every artifact points back to the prior one, so any deployed model can be traced to its
exact data, features, code, and metrics.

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

## Summary + Key Takeaways

MLOps turns a trained model into a reliable, governed, continuously improved production system. The recurring themes interviewers test are:

- **Training versus serving**: these are separate pipelines that must stay aligned; a feature store and versioning prevent the skew that silently degrades models.
- **Versioning everything**: data, code, features, and model versions must be linked because you can only reproduce and debug a model if you can reproduce its inputs.
- **Drift monitoring over time**: data drift, concept drift, and label drift are the natural decay mechanisms of deployed models; detecting them is the trigger for retraining.
- **Deployment strategies**: canary and blue-green shift traffic gradually or atomically so you can validate and roll back without downtime.
- **Governance and reproducibility**: experiment tracking (MLflow/W&B), a model registry with stage transitions, and model cards are what make MLOps auditable and safe.
- **Continuous feedback**: monitoring, cost control, and retraining loops mean a model is never "done", it enters a cycle of observation and improvement.
- **LLMOps extends MLOps**: prompts, guardrails, token/cost governance, and composite evaluation join the classic feature/training/serving concerns.

When answering MLOps questions, tie every tool and concept back to two goals: keeping training and serving consistent, and keeping production observable so you can detect and recover from silent degradation.

---

## Next

- [15-eval/interview/qa.md](../../15-eval/interview/qa.md) — Evaluation and observability
- [17-security/interview/qa.md](../../17-security/interview/qa.md) — Security and governance
- [14-fine-tuning/interview/qa.md](../../14-fine-tuning/interview/qa.md) — Fine-tuning pipelines
- [13-agents/interview/qa.md](../../13-agents/interview/qa.md) — Agent deployment and serving
- [18-multimodal/interview/qa.md](../../18-multimodal/interview/qa.md) — Multimodal model deployment
