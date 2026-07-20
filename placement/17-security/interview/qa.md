# AI Security Interview Questions

## Q1: What is prompt injection and how do you prevent it?
**A**: Attacker injects instructions to override the system prompt. Prevention: input sanitization, delimiters around user input, least privilege system prompts, guardrails (NVIDIA NeMo, Guardrails AI), output validation, and using separate models for routing vs generation.

## Q2: What are guardrails in AI applications?
**A**: Guardrails enforce safety and output constraints: block toxic content, prevent PII leakage, validate structured output schemas, enforce topic boundaries. Implemented as pre-processing (input check) and post-processing (output check) layers.

## Q3: How do you detect and prevent PII leakage in LLM outputs?
**A**: Use NER models or regex patterns to scan outputs for emails, phone numbers, SSNs. Implement redaction or masking. Train or fine-tune models to avoid generating PII. Log and audit PII detection events.

## Q4: What is model poisoning and how do you defend against it?
**A**: Attacker corrupts training data to inject backdoors or degrade performance. Defense: data provenance tracking, anomaly detection on training data, differential privacy, re-training on clean data, validating model behavior on holdout sets.

## Q5: How do you secure API keys and secrets in LLM applications?
**A**: Use environment variables or secrets manager (AWS Secrets Manager, Azure Key Vault, HashiCorp Vault). Never hardcode in code or prompts. Rotate keys regularly. Use API key rate limiting and access control.

## Q6: What is adversarial prompting and how do you mitigate it?
**A**: Crafted inputs designed to bypass safety filters (jailbreaking, role-playing, encoded prompts). Mitigation: input normalization, perplexity-based detection, refusal training, adversarial training, human-in-loop for suspicious inputs.

## Q7: How do you implement content filtering for AI applications?
**A**: Use classification models (content moderation APIs from OpenAI, Azure, Google) and keyword blocklists. Apply at input and output stages. Use tiered filtering: block illegal content, warn for sensitive, pass safe. Log false positives for tuning.

## Q8: What is supply chain security for AI models?
**A**: Securing the model lifecycle: verify model provenance (signed checkpoints), scan dependencies for CVEs, use trusted registries (Hugging Face with provenance), pin versions, audit all training data sources.

## Q9: How do you handle multi-tenant isolation in AI services?
**A**: Per-tenant system prompts and data stores. No cross-tenant data leakage. Use tenant IDs in logging and rate limiting. Run tenant-specific guardrails. For fine-tuned models, isolate per-tenant model endpoints.

## Q10: What compliance frameworks apply to AI systems?
**A**: EU AI Act (risk-based), GDPR (data privacy, right to explanation), HIPAA (medical data), SOC 2 (security controls). Requirements: explainability, bias testing, data retention policies, human oversight for high-risk applications.

## Practice Checklist
- [ ] Can implement prompt injection defenses
- [ ] Can set up guardrails for an LLM app
- [ ] Can scan for PII in outputs
- [ ] Can build a content moderation pipeline
- [ ] Can design a secure multi-tenant AI architecture
