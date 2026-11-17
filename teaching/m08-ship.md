# Module 8 — Ship it: Docker, CI, deploy, monitor

"Deployed and monitored" is the resume sentence that makes the projects real.
You already have Docker and docker-compose patterns from rag-service — this
module packages them into one deployable agent.

---

## 8.1 Dockerfile for a FastAPI service (multi-stage, small, safe)

```dockerfile
FROM python:3.12-slim AS base
WORKDIR /app
COPY pyproject.toml ./
RUN pip install --no-cache-dir .

FROM base AS dev
RUN pip install pytest ruff mypy
COPY . .

FROM python:3.12-slim AS runtime
WORKDIR /app
COPY --from=dev /usr/local/lib/python3.12/site-packages /usr/local/lib/python3.12/site-packages
COPY . .
RUN useradd -m appuser && chown -R appuser /app
USER appuser
EXPOSE 8000
HEALTHCHECK CMD python -c "import urllib.request;urllib.request.urlopen('http://localhost:8000/health')"
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Why each line: slim base + multi-stage = small image; non-root user = container
security 101 (a question you may get); healthcheck = the deploy platform can
actually tell if you're alive.

## 8.2 CI that means something (GitHub Actions)

```yaml
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {python-version: "3.12"}
      - run: pip install -e ".[dev]"
      - run: ruff check .
      - run: mypy .
      - run: pytest -q
```

A red build blocks merge; a green build is the *evidence* the project is not a
demo. Lint + types + tests on every push, same as your Laravel pipeline.

## 8.3 Deploy to one platform, once

Render/Fly.io/Railway for the first deploy (fastest path to a URL):

- env vars in the dashboard or `fly secrets` — **never** in the image,
  never in git (pydantic-settings reads them at boot; bad config = loud crash,
  which is what you want).
- one health endpoint `/health` that checks dependencies (DB reachable, LLM
  key present), not just "process alive".
- a UAT/free-tier instance is enough; the sentence "deployed on Render with
  CI, health-checked, monitored" is what matters, not the provider.

## 8.4 Logging that survives 2am

Structured JSON logs, one line per event:

```python
logger.info("agent.step", extra={"call_id": id, "state": s, "step": n,
                                 "tokens": t, "cost_usd": c})
```

- request/call id on every line (correlation)
- tool calls and writes logged like money movements (they are)
- errors with stack trace + context, never swallowed by bare except
- log the refusal path too — it's a product metric, not just a branch

## 8.5 Monitor: two checks beat zero dashboards

1. Uptime check hitting `/health` every minute (free: UptimeRobot, or a
   GitHub Action cron) with alert to email/Slack.
2. A daily cost/latency roll-up (cron job reading your Langfuse traces or
   logs) — the number you show an interviewer from your own phone.

## 8.6 The complete loop (what "shipped" means)

```
push -> CI green -> deploy -> /health ok -> uptime monitored ->
traces in Langfuse -> daily cost report -> a bad answer becomes a golden-set row
```

That loop is the difference between "I built a project" and "I run a service."
Interviewers can tell in two questions; after this module, you can't fake not
having it — you'll have the URL.

## Exercise

Deploy the telecalling agent (or rag-service) end-to-end: Dockerfile, CI on
push, one platform deploy, /health, uptime check, one week of traces. Then put
the URL and the monitoring screenshot on the resume.
