# Apply pipeline

Discovery → verification → scoring → assembly → **one human click**.

```
placement/
  job-radar/
    job_radar.py        find live roles on employers' own ATS boards
    tailor.py           score one JD against your resume
    boards.json         24 verified public board slugs
  apply/
    profile.json        your application data - the only file you edit
    apply.py            prepare a role, log it, show the funnel
    tracker.py          follow-up clock and the real pipeline report
    fill.template.js    browser form filler (apply.py inlines the profile)
    test_fill.mjs       headless test for the generated filler
    out/                generated, one .js and one .md per prepared role
    applications.jsonl  append-only event log
```

## The workflow

```bash
# 1. what is actually open and worth your time
cd placement/apply
python apply.py list

# 2. assemble one application
python apply.py prepare --company mindtickle --title "AI Product Engineer"

# 3. open the job URL, F12 -> Console, paste out/<role>.js
#    green = filled, amber = needs you, then attach the resume and click Submit

# 4. record that it happened
python apply.py sent --company mindtickle --title "AI Product Engineer"
python tracker.py stage --company mindtickle --title "AI Product Engineer" --stage screen

# 5. every morning
python tracker.py due
```

## Why the last click is manual

Not caution for its own sake. Three concrete reasons:

1. **The ATS records what was submitted.** A wrong notice period, a mis-ticked
   "I require sponsorship", the wrong CTC — any one of those loses the role, and
   reviewing fifteen highlighted fields takes fifteen seconds.
2. **Browsers block scripts from attaching files.** The resume upload is a click
   either way. There is nothing to automate.
3. **Auto-submit is a terms-of-service problem with a real downside.** LinkedIn
   and Naukri prohibit bots and enforce it with CAPTCHAs and account limits.
   Greenhouse, Lever and Ashby have no public submit endpoint at all — submitting
   means driving a browser through a form that changes weekly.

What is genuinely expensive is reading a 900-word JD, deciding fit, and writing
six bullets. That is the part this does.

## What each script actually guarantees

`job_radar.py`
- Queries only public ATS APIs — the same endpoints the company's own careers page calls.
- Never treats "last modified" as "posted". Greenhouse's list endpoint has no
  first-published date, so it fetches the detail record instead.
- Flags a role EXPIRED when the employer's own `application_deadline` has passed.
- Defaults to India. `--remote` adds location-agnostic remote only — "Remote, US"
  is not remote from Patna and is filtered out.

`tailor.py`
- Counts how many of the skills a JD names you can actually prove, using a
  curated lexicon, not TF-IDF over prose.
- Pulls evidence only from `PROFESSIONAL EXPERIENCE` and `PROJECTS`. A skills
  list is a claim; a bullet is a claim you can be asked to defend.
- Names the gaps and separates "learnable" from "different ecosystem".

`apply.py`
- Builds the cover note only from sentences already in your resume. Nothing is
  invented, and no metric is fabricated.
- Deduplicates evidence so three skills mapping to one sentence do not produce
  the same bullet three times.
- Leaves `null` profile fields blank rather than guessing them.

`fill.template.js`
- Never clicks Submit. Never touches the submit control.
- Never answers ethnicity, gender, veteran or disability questions.
- Never guesses a notice period or CTC. Blank in `profile.json` means blank in the form.
- Uses the native value setter so React-controlled forms (Greenhouse, Lever)
  actually update their state instead of silently reverting.

`tracker.py`
- Reads the append-only log. No spreadsheet to drift.
- Day 7: follow up. Day 14: second follow-up. Day 21: close it.
- Renders `placement/applications.md`, which is the real pipeline.

## Tests

```bash
python apply.py prepare --company mindtickle --title "AI Product Engineer"
node test_fill.mjs out/mindtickle-ai-product-engineer.js
```

16 checks: standard fields fill correctly, null values stay blank, file inputs
are reported rather than skipped, EEO questions are untouched, unknown required
fields are surfaced, and the submit control is never clicked.

## Fill these in `profile.json`

`notice_period`, `current_ctc`, `expected_ctc`, `earliest_start`, `portfolio`,
`resume_url`.

Every ATS asks for the first four. Answer them once here and every future
application fills itself. `portfolio` stays `null` until `rag-service` is a
public repo — do not put a private GitHub link in an application.
