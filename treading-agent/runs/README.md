# Runs

Trace output from the lessons. Created automatically by `lessons/common.py`.

- `l01.jsonl` — agent loop steps
- `l02.jsonl` — tool validation
- one `.jsonl` per run name

Git-ignored on purpose: traces contain prompts and data. Read them locally, never commit them.

```powershell
Get-Content runs/l01.jsonl -Tail 5
```
