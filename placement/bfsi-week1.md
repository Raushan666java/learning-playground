# BFSI × AI — Week 1 execution sheet

**Week 1: Thu 19 Nov – Wed 25 Nov 2026.**
Track: `bfsi-ai-track.md` (primary). Phase 1 — banking domain.
Budget: 40 min tonight, then 2 hrs on weekdays, 4 hrs Saturday, 2 hrs Sunday ≈ **16 hrs**.

Rule for the week: **you write, I review.** Every definition below must be in your
own words. Nothing copied from a website. If you can paste a sentence you found,
you don't own the term yet.

---

## Day 1 — Thu 19 Nov — 40 minutes (admin + first term)

- [ ] Write your **degree + branch** at the bottom of this file
- [ ] Write your **Givni notice period** (from the appointment letter) at the bottom
- [ ] `python --version` → must print 3.11 or newer; `pip install pandas scikit-learn` 
- [ ] Create the repo folder `bfsi-ai/` in `learning-playground`, `git init` inside it, one README line: *"BFSI AI portfolio — policy assistant, credit model, statement extractor."*
- [ ] **First glossary line, own words:** `CASA = ______`

## Day 2 — Fri 20 Nov — 2 hrs — How a bank earns

Read: SBI or HDFC annual report, **"Notes to Accounts"** → advances, deposits, provisioning. 5 pages, not more.

- [ ] Define, own words: **CASA**, **NIM**, **fee income**, **loan book**, **provisioning**
- [ ] Answer in 3 lines: *why does a bank with 45% CASA make more money than one with 25%?*

## Day 3 — Sat 21 Nov — 4 hrs — GL and double-entry (the core skill)

Read: anything on bank general ledger structure + balance sheet basics.

- [ ] Define: **GL**, **posting**, **double-entry**, **chart of accounts**
- [ ] Hand-write the journal entries for: *customer deposits ₹10,000 cash into savings*
      → which account debits, which credits, and why the balance sheet still balances
- [ ] **Build it (your code, ~60 lines):** `bfsi-ai/ledger.py`
      - `post(entries)` where each entry is `(account, debit_paise, credit_paise)`
      - reject any batch where total debits ≠ total credits
      - money as **integer paise**, never float
      - `balance(account)` **derived** from the posting log, not stored
      - 5 tests: balanced post OK · unbalanced post rejected · balance derives correctly ·
        deposit of ₹10,000 gives 1000000 paise · two postings to same account sum
- [ ] Commit it

## Day 4 — Sun 22 Nov — 2 hrs — Payment rails

Read: `npci.org.in/what-we-do` (UPI, IMPS, NACH, AEPS pages).

- [ ] Define: **NEFT**, **RTGS**, **IMPS**, **UPI**, **AEPS**, **NACH**, **clearing**, **settlement**, **NPCI**
- [ ] Make a table: rail · per-transaction limit · timing · is it real-time · who settles
- [ ] Answer in 2 lines: *what is the difference between clearing and settlement?*

## Day 5 — Mon 23 Nov — 2 hrs — Correspondent banking

- [ ] Define: **nostro**, **vostro**, **correspondent bank**
- [ ] Answer in 3 lines: *a bank in India pays a supplier in Germany. Trace the money through nostro/vostro.*

## Day 6 — Tue 24 Nov — 2 hrs — KYC, AML, fraud

Read: RBI Master Direction on KYC (skim, don't read all 100 pages).

- [ ] Define: **KYC**, **CKYCR**, **AML**, **mule account**, **structuring**, **chargeback**
- [ ] Answer in 3 lines: *name three AML typologies and what each one looks like in transaction data*

## Day 7 — Wed 25 Nov — 2 hrs — Prove you own it

- [ ] Paste all 25 terms into `bfsi-ai/glossary.md`, own words, one sentence each
- [ ] **Record yourself for 3 minutes** explaining: what a bank's GL is, why double-entry,
      and what reconciliation is. Phone camera is fine. Watch it once. Note one thing that was bad.
- [ ] Run the ledger tests: `pytest -q` → all green
- [ ] Commit and push

---

## Definition of done for the week

| Check | Criterion |
|---|---|
| Glossary | 25 terms, own words, no copying |
| Code | `ledger.py` with 5 passing tests, integer paise, derived balance |
| Speaking | 3-minute recording exists, watched once |
| Admin | degree + branch + notice period written below |

If all four are true on Wed 25 Nov, Week 2 (statistics + first classifier) starts on time.
If the glossary or the ledger is missing, Week 2 does not start — you repeat Week 1.

---

## What to send me

After each day, paste into the chat:

1. the day's definitions, and
2. the code you wrote (for Day 3), or the table (Day 4)

I grade against the definition of done and tell you exactly what's wrong.
I will not write the code. That's the rule we agreed.

---

## Admin answers (fill these in tonight)

```
Degree:            ______________________
Branch:            ______________________
Year completed:    ______________________
Givni notice period: ______ days
Earliest join date if offer in Feb 2027: ______________________
```
