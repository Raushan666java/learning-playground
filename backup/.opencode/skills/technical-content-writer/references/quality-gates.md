# QUALITY GATES — blocking checklist

**No content ships until every item below passes.** This is the final gate before publish.

---

## Gate 1: Verification (anti-hallucination)

- [ ] Every API name, method, class, CLI flag, config key, and environment variable verified against a primary source **this session**
- [ ] Every version number and minimum-version claim verified
- [ ] Every default value verified
- [ ] Every error message shown is real (not invented)
- [ ] Every benchmark number, percentage, latency figure, or scale metric has a real source
- [ ] Inline `TODO(verify)` / `Unverified` markers count = **0**

---

## Gate 2: Execution

- [ ] Every code block has been executed in this environment (or explicitly marked `⚠️ Not executed in this environment`)
- [ ] Every code block output is **real captured output**, not a plausible-looking invention
- [ ] No code block uses a name that wasn't verified (function, flag, key, path)
- [ ] If code failed to execute, the failure is documented and the block is removed or fixed

---

## Gate 3: Diátaxis purity

- [ ] Content is exactly **one** of: tutorial, how-to guide, reference, explanation
- [ ] No mixing: a tutorial does not become reference halfway through; a how-to does not explain theory
- [ ] The structure matches the skeleton in `references/structures.md` for the chosen type

---

## Gate 4: Style (mechanical checks)

- [ ] Tutorial/how-to: second person, imperative ("Run the migration")
- [ ] Reference/explanation: third person, present tense ("The server returns")
- [ ] Active voice throughout
- [ ] All headings sentence case ("Configure the database", not "Configure The Database")
- [ ] All headings keyword-front-loaded
- [ ] Zero banned marketing words (robust, seamless, powerful, cutting-edge, game-changing, effortless, blazing, rock-solid, bulletproof, magical, delightful, unlock)
- [ ] Zero filler transitions (furthermore, moreover, additionally, let's dive in, buckle up, in today's rapidly evolving landscape)
- [ ] Zero weak words (simply, just, obviously, easily)
- [ ] No emoji in headings or body of reference/explanation content
- [ ] Sentences target under 25 words; none exceed 35

---

## Gate 5: Anti-slop pass

- [ ] `grep` sweep for red flags returns zero hits (see `references/anti-slop.md` for the exact patterns)
- [ ] No paragraph restates its heading as first sentence
- [ ] No conclusion restates the introduction
- [ ] No "it depends" without the actual variables
- [ ] No symmetric lists without trade-off explanation
- [ ] Reading aloud produces no cringe

---

## Gate 6: Code-output alignment

- [ ] Every code block that shows output shows **real captured output**
- [ ] Output format matches what the command actually prints
- [ ] No ellipsis (`...`) in output unless the real output has it

---

## Gate 7: Stack-specific accuracy

- [ ] Laravel/PHP content: PHP↔Python mapping present where relevant (`array`↔`list`, `assoc array`↔`dict`, `Collection`↔`generator`)
- [ ] FastAPI/RAG/agent content: exact package version stated, current documented API used (not deprecated patterns)
- [ ] Docker commands use current best practices (`--host 0.0.0.0`, `COPY . .`, multi-stage where appropriate)

---

## Gate 8: File hygiene

- [ ] File saved as UTF-8, LF line endings
- [ ] No trailing whitespace
- [ ] Code blocks fenced with correct language tags
- [ ] Links to external sources are absolute URLs, not relative
- [ ] Images (if any) have descriptive alt text

---

## How to use

1. Copy this checklist into a scratch file
2. Run each check against your draft
3. If any item fails, fix it
4. When all pass, mark the content **READY**

**Do not skip gates. Do not "come back to it."** A gate failure means the content is not done.