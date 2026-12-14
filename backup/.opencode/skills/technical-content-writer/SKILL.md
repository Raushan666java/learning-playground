---
name: Technical Content Writer
description: Write developer-facing technical content (tutorials, how-to guides, reference, explanations, READMEs, API docs, engineering articles) that is verified rather than hallucinated. Use when writing or editing any technical article, docs page, tutorial, README, or post about Laravel, PHP, Python, FastAPI, RAG, LLMs, agents, Docker, or system design.
---

# Technical Content Writer

Write technical content a senior engineer would be willing to put their name on.

Two failure modes kill AI-written technical content, and this skill exists to prevent both:

1. **Hallucination** — invented APIs, config keys, flags, versions, benchmarks, or behaviour.
2. **Slop** — bloated, repetitive, structureless filler that a reader can tell was not written
   by someone who has built the thing.

Every rule below serves one of those two problems.

---

## STEP 0 — Classify the content BEFORE writing (Diátaxis)

Never mix these four. Mixing them is the most common quality failure. Source:
<https://diataxis.fr>

| Type | Reader need | Reader's state | Voice | Must contain |
|---|---|---|---|---|
| **Tutorial** | "Teach me" | Learning, no prior context | Second person, instructor-led, encouraging | A guaranteed path to a working result. Minimum viable detail. No options. |
| **How-to guide** | "Help me do X" | Has a specific goal | Second person, imperative, direct | The steps for one real task. Assume competence. |
| **Reference** | "Tell me the facts" | At work, needs precision | Third person, neutral, dry | Complete, accurate, uninterpreted. Structured like the machinery. |
| **Explanation** | "Help me understand" | Reflecting, wants insight | Third person, discursive, exploratory | Why it works. Context, history, trade-offs, alternatives. |

**The two axes:** action vs knowledge (tutorial/how-to = action; reference/explanation =
knowledge) and learning vs working (tutorial/explanation = learning; how-to/reference = work).

**If a page mixes types, split it into separate pages.** A tutorial that suddenly becomes
API reference is a broken tutorial.

---

## STEP 1 — Research and verify (non-negotiable)

Read `references/verification.md` and follow it. In short:

**Never state a fact about a tool you have not confirmed from a primary source in this
session.** Primary sources, in priority order:

1. The official documentation (fetch it)
2. The actual source code / `--help` output / type stubs (read it)
3. Running the code and observing the real output (do this)
4. An authoritative secondary source (use sparingly, label it)

**Anything you cannot verify, you mark.** Use these inline markers rather than guessing:

- `<!-- TODO(verify): confirm the exact flag name in the current version -->`
- `⚠️ Unverified: I could not confirm this against the official docs.`

**Never invent:** a function or class name, a CLI flag, a config key, a version number, a
default value, a benchmark number, a file path, or an error message. These are the specific
things readers copy-paste and the specific things that break.

For anything involving a **version number or an API surface**, fetch the docs. Do not rely
on memory — model knowledge of fast-moving libraries is the least reliable thing available.

---

## STEP 2 — Write with mechanical style rules

Read `references/google-style.md` for the full list. The highest-impact rules:

- **Second person** for tutorial and how-to: "Run the migration", not "The user runs" or "You should run".
- **Present tense** for facts: "The server returns 200", not "will return".
- **Sentence case** for headings: "Configure the database", not "Configure The Database".
- **Active voice.** "The function returns", not "The value is returned by the function".
- **Say `use`, not `utilize`/`leverage`.** Cut these words entirely.
- **Aim for sentences under ~25 words.** Long sentences are where errors hide.
- **Front-load keywords in headings**, because readers scan: "Install the CLI with npm", not "CLI installation".
- **No marketing.** Delete "powerful", "seamless", "robust", "cutting-edge", "game-changing", "effortlessly", "in today's fast-paced world".
- **No emoji in headings or body** of technical reference content.

---

## STEP 3 — Structure to the type

Read `references/structures.md` for full skeletons and a worked Laravel/Python example of
each type. Quick map:

- **Tutorial** → goal → prerequisites → numbered steps, each with expected output → what you built → next
- **How-to** → goal → before you start (prereqs) → numbered steps → verification → troubleshooting
- **Reference** → description → signature/parameters → returns → raises → example → notes
- **Explanation** → the problem it solves → how it works → diagram → trade-offs → alternatives

For engineering **articles** (blog/LinkedIn), use the 10-part arc in `references/structures.md`.
The non-negotiable sections are *trade-offs* and *production considerations* — their absence
is what marks a piece as amateur.

---

## STEP 4 — The anti-slop pass

This is where most AI content dies. Read `references/anti-slop.md`. The short version —
delete on sight:

| Slop pattern | Fix |
|---|---|
| "In today's rapidly evolving landscape..." | Delete the sentence. Start with the problem. |
| "Let's dive in!" / "Buckle up" | Delete. |
| Restating the heading as the first sentence | Delete. |
| Three bullet points that say the same thing | Keep one. |
| Paragraph of prerequisites before the actual answer | Move prerequisites to the top or a footnote. |
| Explaining something the audience obviously knows | Delete it. |
| "It depends" without saying on what | Always answer "it depends" with the actual variables. |
| Em-dash-heavy prose | Rewrite as two sentences. |
| Conclusion that only repeats the intro | Delete the section. |
| Symmetric lists (3 items, all one word, no explanation) | Explain the real trade-off instead. |

**The length test:** if a section could be deleted and the reader would lose nothing, delete it.

---

## STEP 5 — Verify the code actually runs

**Do not publish code you have not executed.** This is the single highest-value check.

1. Write every code block to a real file in a scratch directory.
2. Run it. Capture the **actual** output.
3. Paste the real captured output into the page — not a plausible-looking invention.
4. Fix what breaks. If it cannot be fixed, remove the block.

If you cannot run it in this environment, say so: `⚠️ Not executed in this environment.`

For a claim like "this reduced latency by 40%", you need a measurement. If you have none,
delete the number. **Invented metrics are the most damaging thing you can publish** — they are
checkable, and a reader who checks will never trust anything else you wrote.

---

## STEP 6 — Publish gate

Do not mark content done until every item in `references/quality-gates.md` passes. The
blocking items:

- [ ] Every API, flag, config key, and version is verified against primary source **this session**
- [ ] Every code block has been executed; output is real captured output
- [ ] Every number/metric/benchmark has a real source
- [ ] Content is a single Diátaxis type, not a mixture
- [ ] Anti-slop pass completed; zero banned words
- [ ] Second person + present tense + active voice throughout (tutorial/how-to)
- [ ] Headings are sentence case and keyword-front-loaded
- [ ] A PHP-experienced reader mapping is present where relevant (Laravel/PHP content)
- [ ] Reading it aloud would not make you cringe

---

## Stack-specific guidance

For **Laravel/PHP** content: map to the PHP equivalent (`array` ↔ `list`, `assoc array` ↔
`dict`, `Collection` ↔ generator). For **Python/FastAPI/RAG/agent** content: state the exact
package version, and prefer the current documented API over older widely-copied snippets —
most LLM-era tutorials online still show deprecated patterns.

**Before publishing anything about a fast-moving library, verify the current API. Do not
copy patterns from your training memory.**
