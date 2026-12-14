# treading-agent — the trading agent project

Everything trading-related lives in this folder. It runs offline with no API key,
produces real numbers, and is honest about what those numbers do and do not prove.

**Status: the machine is complete. The edge is not proven. Do not attach money.**

- Full audit, 8 bugs fixed, 10 open risks → [`trading/ANALYSIS.md`](trading/ANALYSIS.md)
- Architecture, commands, policy → [`trading/README.md`](trading/README.md)

---

## Quick start (offline, ₹0, no key)

```powershell
cd C:\xampp\htdocs\learning-playground\treading-agent

python trading/backtest.py              # is the engine honest?
python trading/run_paper.py             # broker + risk machinery
python trading/run_agent_paper.py       # the full agent chain
python trading/walkforward.py           # agent vs buy&hold vs SMA vs random
python -m pytest tests -q               # 89 tests, no network
```

Live model (optional, costs money):

```powershell
Copy-Item trading/.env.example trading/.env    # add OPENAI_API_KEY
python trading/run_agent_paper.py --live
```

---

## The chain

```
bars -> features -> analyst -> conviction -> RISK -> paper broker -> report
                        |                       |
        FakeAnalyst (free, offline)      clamps weight, daily loss,
        LLMAnalyst (JSON, cache,         drawdown kill switch
        budget, fail-closed)
```

Two rules that make it a system rather than a script:

1. **The model cannot size a position.** It emits an opinion; `strategy.py` maps
   it to a weight; `risk.py` clamps it. No path from text to quantity.
2. **The model cannot override risk.** When drawdown crosses 15%, the engine
   liquidates and stops, whatever the analyst says.

---

## Current results (synthetic data)

```
start 100,000 -> final 86,327.83  (-13.67%)
max drawdown 15.26%   fills 16   costs 655.80
kill switch: TRIGGERED at 15.2% drawdown

walk-forward mean:  agent -4.0%   buy&hold +9.0%   sma20/50 +6.9%   random -1.7%
agent beats buy&hold: 3/10 seeds   agent beats random: 4/10 seeds
analyst hit rate: 48.9% vs 47.7% base rate (568 calls) -> no measurable edge
```

That is the correct output for this stage. Synthetic data proves the plumbing;
it says nothing about markets. The kill switch firing is the risk layer doing its
job on a bad signal.

---

## Folder layout

```
treading-agent/
├── trading/                ← the project
│   ├── data.py             ← CSV loader + reproducible synthetic bars
│   ├── features.py         ← indicators, bars[:i] only (no lookahead)
│   ├── backtest.py         ← Phase 0 engine + random control
│   ├── risk.py             ← position cap, daily loss, kill switch
│   ├── engine.py           ← one execution loop
│   ├── analyst.py          ← FakeAnalyst (offline) + LLMAnalyst (live)
│   ├── strategy.py         ← opinion -> target weight
│   ├── run_paper.py        ← Phase 1 machinery test
│   ├── run_agent_paper.py  ← full agent chain
│   ├── walkforward.py      ← OOS comparison vs baselines
│   ├── ANALYSIS.md         ← audit: bugs, evidence, open risks
│   └── README.md           ← architecture + policy
├── tests/                  ← 89 offline tests (trading + agent service)
├── agent/                  ← support-agent service (LLM layer reference)
├── lessons/                ← learning files
├── capstone/  exercises/  notes/  reference/  runs/
├── requirements.txt
└── docker-compose.yml
```

---

## Phase gates

| Phase | Gate | Status |
|---|---|---|
| 0 | Random ≈ market − costs | ✅ |
| 1 | 60 days paper, kill switch verified | ✅ mechanism |
| 2 | Rule baseline beats buy&hold on **real** data, OOS | ⬜ next |
| 3 | Analyst beats the rule baseline, OOS | ✅ built, ❌ no edge |
| 4 | Tiny live (₹5–10k, no leverage) | ⬜ blocked on 2 |
| 5 | 12 profitable months | ⬜ |

The next action is not "improve the prompt". It is: **real NSE daily bars, split
adjusted, same report.** Everything above is a test of the machine, not the market.
