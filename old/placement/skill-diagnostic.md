# Skill diagnostic — 75 minutes, closed book, no AI

**Purpose:** turn "I feel weak" into a number. You cannot fix a feeling; you can fix
a score.

**Rules:**
- 75 minutes. Timer on.
- **No Google, no ChatGPT, no Copilot, no notes.** If you look something up, the
  score is worthless and you'll walk into an interview believing a lie.
- Write answers in the file below each question. Code where asked — real, runnable
  code, not pseudocode.
- When done, paste the whole file into the chat. I grade it against the rubric in §8.

**Do not skip questions because you're unsure.** "I don't know" is a valid and
useful answer — it's data. Guessing confidently is worse.

---

## Section A — Python (15 min, 4 questions)

**A1.** What's the difference between a list and a generator? Give one case where a
generator is the correct choice and one where it's wrong.

```
```

**A2.** This code has a bug. Find it and fix it.

```python
def add_item(item, bucket=[]):
    bucket.append(item)
    return bucket

print(add_item(1))   # [1]
print(add_item(2))   # expected [2], actual ???
```

```
```

**A3.** What does `try/except/finally` guarantee, and what does `finally` do if the
`try` block raises and the `except` block also raises?

```
```

**A4.** Write a function that takes a list of dicts (each with `amount` and
`currency`) and returns totals per currency. Amounts are integers in paise. Handle
an empty list.

```python

```

---

## Section B — SQL (15 min, 3 questions)

Assume `accounts(id, name, balance_paise)` and `postings(id, account_id, amount_paise, created_at)`.

**B1.** Write a query returning each account's name and its **derived** balance
(sum of postings). Include accounts with no postings.

```sql
```

**B2.** What's the difference between `WHERE` and `HAVING`? Give a query where
using the wrong one produces a silently incorrect result rather than an error.

```
```

**B3.** `ROW_NUMBER()`, `RANK()` and `DENSE_RANK()` — what's the difference? Give a
result set where all three differ.

```
```

---

## Section C — API and backend (15 min, 3 questions)

**C1.** You have `POST /transactions` that moves money between two accounts. A
client retries after a timeout. Describe exactly how you stop a double debit.
Name the mechanism, where it's stored, and what the second request returns.

```
```

**C2.** Your API is slow under load — p99 went from 200ms to 4s. List the first four
things you'd measure, in order, and what each would tell you.

```
```

**C3.** What's the difference between authentication and authorisation? Give one
concrete bug that happens when you confuse them in a multi-tenant app.

```
```

---

## Section D — LLM systems (15 min, 3 questions)

**D1.** You're building Q&A over a 300-page policy document. Walk through your
pipeline end to end: chunking, embedding, retrieval, ranking, generation, citation.
Name the specific decisions you'd make and one trade-off for each.

```
```

**D2.** How do you know your RAG system is good? Name the metric, how you build the
test set, and what number you'd consider acceptable.

```
```

**D3.** A user asks a question the documents don't answer. What should the system
do, and how do you make that behaviour reliable rather than hoping?

```
```

---

## Section E — DSA (10 min, 2 questions)

**E1.** Write a function that returns the length of the longest substring without
repeating characters. `"abcabcbb"` → 3. State the time complexity.

```python

```

**E2.** Given a list of integers, return the two indices that sum to a target, or
`None`. State the time complexity and why your approach is better than the naive one.

```python

```

---

## Section F — System design (5 min, 1 question)

**F1.** Design a leaderboard for 1 million players: top 100 global, plus "my rank".
What data structure, where, and how do you keep it fresh? What breaks at 10×?

```
```

---

## Section G — Debugging (5 min, 1 question)

**G1.** A production endpoint returns 500 for 2% of requests, only between 9 and 10am.
Walk me through your first 30 minutes. What do you look at, in what order?

```
```

---

## 8. Scoring rubric

Each question is worth **2 points**:

| Score | Meaning |
|---|---|
| **2** | Correct, and you explained *why* / named the trade-off |
| **1** | Partly right — right idea, missing mechanism, or works but you can't justify it |
| **0** | Wrong, blank, or confidently wrong |

Max = **34** — 17 questions (A4, B3, C3, D3, E2, F1, G1) at two points each.

| Total | Verdict | What it means |
|---|---|---|
| **28–34** | **Interview-ready now.** Your feeling is impostor syndrome, not a skill gap | Start applying this week. Do not quit anything |
| **21–27** | **3–4 weeks of targeted work** | You can build; you can't yet *explain*. Fix the explanations, apply in parallel |
| **13–20** | **6–8 weeks of structured work** | Real gaps, but narrow ones. Almost always SQL + one of LLM/SQL depth |
| **≤12** | **Needs 10–12 weeks** | Genuine foundation work, and quitting still isn't the answer — see §9 |

**Section scores matter more than the total.** A 20 made of A=8, D=8, B=2, C=2 is a
different problem from a 20 made of B=8, C=8, A=2, D=2.

---

## 9. What the score does and doesn't mean

**A low score does not mean you can't build.** Your repos say you can: a retrieval
pipeline measured at Recall@4 0.93, 35 passing tests, a 9-state machine that cut
cost 37×. Weak engineers don't write evaluation harnesses — they skip them.

What a low score usually means is one of these three:

1. **You've never had a senior review your code.** Three years alone in a small
   shop means nobody ever said "that's wrong, here's why". That's an environment
   gap, and it's fixed by changing environment.
2. **You can build but not perform.** Interviewing is a separate skill: talking
   while coding, explaining trade-offs, handling "why not X?". Trainable in 4 weeks.
3. **You've memorised patterns without the mental model.** Common when work is
   repetitive CRUD. Fixed by rebuilding the fundamentals from the inside — the
   ledger, the evaluator, the reconciliation, all written by hand.

**None of the three is fixed by studying alone in a room for three months.** All
three are fixed by: deliberate practice + *feedback from someone better* + a
deadline. A job with code review gives you all three. A study break gives you one.

Which is why §10 exists.

---

## 10. The decision rule, written before the result

Take the test. Then:

| Result | Action |
|---|---|
| **28+** | Apply this week. Nothing to fix. Your problem was never skill |
| **21–27** | Apply this week **and** do 3 weeks of explanation practice. Do not quit |
| **13–20** | Apply **and** run the 8-week curriculum. Still do not quit — you need income and a mentor more than you need hours |
| **≤12** | Apply to the ₹30–45k Patna roles **first**, then run 10–12 weeks of fundamentals. Quitting is allowed **only** after 31 Dec, if no offer has landed |

**The rule that doesn't change:** the test tells you *what to study*, never *whether
to quit*. Quitting is a financial decision, and at ₹13,800 the answer is "take a
₹40k job first, then study on top of it".

---

## 11. After you send it

I grade it question by question, in writing, and give you the four things to fix in
order of impact. Then you decide — with a number instead of a feeling.
