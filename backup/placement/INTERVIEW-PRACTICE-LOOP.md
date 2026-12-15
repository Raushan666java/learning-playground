# Interview practice loop

Resume from [CURRENT-STATE.md](../CURRENT-STATE.md). Use this guide alongside the existing [hiring sprint](1-MONTH-HYPER-SPRINT.md) and [Python problem queue](150-PROBLEMS-PYTHON-MASTER.md).

## One focused session

1. **Study for 10 minutes.** Read one section and trace one example. Choose a specific skill, such as deciding when to reset Kadane's running sum.
2. **Close the lesson.** Explain the rule from memory in plain English, with a tiny example. If you get stuck, write down the precise gap before reopening the source.
3. **Take a short test.** Spend 15–20 minutes on a new prompt. For code, state your approach before typing and test an edge case before checking the answer. Record any hints or time you needed.
4. **Correct and retry.** Identify the first wrong decision. Explain why it was wrong, then fix it and try a small variation. Record whether you needed help on the first attempt.
5. **Schedule a retest.** Use the next day, three days later, and a week later as starting intervals. A failed retest goes back to the next day. Change the values or constraints so you have to retrieve the idea.

Practice testing and distributed practice have strong research support for retention. The session lengths and intervals above are defaults you can adjust based on your results. [Learning techniques review](https://journals.sagepub.com/doi/10.1177/1529100612453266) · [Retrieval practice study](https://pubmed.ncbi.nlm.nih.gov/16507066/)

## Practice the actual interview tasks

| Interview area | Practice in this repo | Evidence to produce |
| --- | --- | --- |
| Python and coding | [DSA practice](../03-dsa/01-arrays-strings/README.md) | Explain the approach, write a solution from scratch, test an edge case, and give complexity. |
| API and SQL | [Backend](../05-backend/README.md) | Sketch an API and schema, write a query, and test one failure case. |
| Applied AI | [GenAI and LLMs](../08-genai-llm/README.md) | Evaluate a retrieval answer with a citation and a question that the sources cannot answer. Explain one failure. |
| System design | [System design](../12-system-design/README.md) | Draw the request flow, explain the data model, and defend one reliability or cost trade-off. |
| DevOps and operations | [MLOps](../13-mlops/README.md) | Diagnose a failed deployment using a health endpoint or logs. Explain how to recover. |
| Experience and communication | [AI engineer mock](../10-interview-prep/indian-mnc-ai-engineer/MOCK-01-interview.md) | Give a concise example of your own work, the trade-off you made, and how you checked the outcome. |

Run a mixed mock every three or four sessions. Use an unfamiliar coding or SQL prompt, one design or troubleshooting scenario, and one question about your own experience. Debrief immediately. Start the next session with the weakest item from the mock.

## Confirm readiness with evidence

Score each criterion separately. Use **0** for incorrect or missing, **1** for partial or completed with a hint, and **2** for correct without notes or hints.

| Criterion | What earns 2 |
| --- | --- |
| Reasoning | You explain the rule and why it applies before starting. |
| Correctness | Your answer meets the prompt and preserves its constraints. |
| Verification | You check a meaningful edge case or failure case. |
| Communication | You explain the result, complexity, or trade-off clearly. |

Mark a drill **passed** at 7/8 or higher with no zero and no hints. Confirm a skill after a passing delayed retest on a different prompt. Log actual results in the [existing tracker](../tracker/study_tracker.py) and use your [revision journal](../journals/revision-notes-MASTER-ALL-SESSIONS.md) to save the reason for each mistake.

Use one line per attempt:

```text
Date | skill | prompt | time | hints | score | first error | next retest
```

## Resume now

Read [the Kadane lesson](../03-dsa/01-arrays-strings/day04-prefix-sum-kadane.md), then close it and trace the two pending cases in [CURRENT-STATE.md](../CURRENT-STATE.md). Give the running sum after each element, the best sum overall, and the point where you restarted. Write the Python function after you can explain the trace.
