# Learning Playground

Interview practice for a backend developer moving into AI engineering. Use this repo to write code, run experiments, practice design and operations, and track what you can do without notes.

## Start a session

Use the [Learning Playground app](09-projects/learning-app/README.md) for the Next.js dashboard and React Native study app.

1. Open [the saved checkpoint](CURRENT-STATE.md) and resume your pending drill.
2. Follow the [interview practice loop](placement/INTERVIEW-PRACTICE-LOOP.md). Study one concept, attempt a timed task, review your first mistake, and schedule a delayed retest.
3. Run `python tracker/study_tracker.py` for the current counts. Save useful explanations and mistakes in the [revision journal](journals/revision-notes-MASTER-ALL-SESSIONS.md).
4. Use the [hiring sprint](placement/1-MONTH-HYPER-SPRINT.md) to keep applications and mock interviews moving while you study.

## Study and build

| Goal | Where to work | Evidence to produce |
| --- | --- | --- |
| Refresh Python and solve interview problems | [Python basics](02-python-basics/README.md) · [Problem queue](placement/150-PROBLEMS-PYTHON-MASTER.md) | A timed solution with an explanation, complexity analysis, and edge-case checks |
| Build backend services | [Backend study path](05-backend/README.md) | A validated API with an explicit error contract, access rules, and tests |
| Build AI features | [GenAI and LLM lessons](08-genai-llm/README.md) · [RAG service](09-projects/rag-service/README.md) | A working feature with citations, failure cases, and evaluation results |
| Explain and operate a system | [System design](12-system-design/README.md) · [MLOps](13-mlops/README.md) | An architecture walkthrough, a deploy plan, and a troubleshooting scenario |
| Practice interview delivery | [AI engineer mock](10-interview-prep/indian-mnc-ai-engineer/MOCK-01-interview.md) | A timed scorecard and a concrete correction for each weak answer |

For deeper study, use the [long-term placement plan](placement/END-TO-END-PLACEMENT-PLAN.md) and the [Mango Kite course catalog](https://mangokite.pages.dev/courses).

## Run the project checks

From the repository root, in PowerShell or a shell with Python available:

```sh
python -m pip install -r 09-projects/rag-service/requirements.txt
python -m pytest -q 03-dsa/06-sorting-searching/test_sorting.py
python -m pytest -q 09-projects/retrieval-lab/test_retrieval.py
```

Run the service suite and its retrieval quality gate from the project directory:

```sh
cd 09-projects/rag-service
python -m pytest -q
python eval/check_quality.py
```

The root GitHub workflow runs these same checks. Other projects document their own setup and verification in their project READMEs.
