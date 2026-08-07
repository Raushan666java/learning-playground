# MLOps & Production Interview Questions

## Q1: What is MLOps and how is it different from DevOps?
**A**: MLOps extends DevOps with ML-specific concerns: experiment tracking, feature stores, model versioning, data/ model drift detection, and model serving. DevOps focuses on code deployment; MLOps adds data and model pipeline management.

## Q2: How does MLflow help with experiment tracking?
**A**: MLflow Tracking logs parameters, metrics, artifacts, and source code for each run. UI lets you compare runs, pick the best model, and register it in the Model Registry. Supports auto-logging for popular frameworks.

## Q3: What is CI/CD for ML pipelines?
**A**: CI: validate data schemas, run data tests, train on small sample, check eval metrics pass threshold. CD: deploy model to staging, run integration tests, then roll out to production with gradual traffic shift. Tools: GitHub Actions, Jenkins, Argo Workflows.

## Q4: How do you detect model drift in production?
**A**: Data drift: input distribution changes (use KL divergence, PSI). Concept drift: relationship between input and target changes (monitor prediction distribution vs actuals). Set alert thresholds and automate retraining triggers.

## Q5: What's the difference between batch serving and real-time serving?
**A**: Batch: precompute predictions on schedule (hourly/daily), store results, serve from DB. Real-time: respond to each request with sub-second latency using REST/gRPC endpoints. Batch is cheaper; real-time is needed for interactive apps.

## Q6: How do you version models and datasets?
**A**: Use MLflow Model Registry or DVC for data/model versioning. Tag models as Staging → Production → Archived. Store dataset snapshots with hash + timestamp. Always link model version to training data version and code commit.

## Q7: What is a feature store and why do you need one?
**A**: Centralized repository for ML features. Ensures training and serving use identical feature computations. Supports point-in-time correct historical lookups. Tools: Feast, Tecton, SageMaker Feature Store.

## Q8: How do you handle model serving at scale?
**A**: Use model servers (Triton, BentoML, Seldon) with auto-scaling. Batch inference requests for GPU efficiency. Cache frequent predictions. Use ONNX or TensorRT for optimization. Monitor latency p99 and throughput.

## Q9: What testing strategies apply to ML pipelines?
**A**: Data tests (nulls, ranges, distributions), model tests (accuracy on slices, fairness, robustness), integration tests (pipeline end-to-end), shadow deployment (serve new model alongside current, compare outputs).

## Q10: Explain the concept of a model registry
**A**: Central place to manage model lifecycle: versioning, metadata, stage transitions, deployment history. MLflow Model Registry is the most common. Enables governance: who approved deployment, what metrics it had, what data it was trained on.

## Practice Checklist
- [ ] Can set up MLflow tracking for an ML project
- [ ] Can build a CI/CD pipeline for model deployment
- [ ] Can implement drift detection monitoring
- [ ] Can deploy a model with a serving framework
- [ ] Can design a feature store schema
