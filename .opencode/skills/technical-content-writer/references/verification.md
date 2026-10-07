# VERIFICATION PROTOCOL — the anti-hallucination rules

The rule: **you may only assert what you confirmed in this session.**

## 1. The claim ledger

Before publishing, every factual claim falls into one bucket:

| Bucket | Meaning | Action |
|---|---|---|
| **Verified** | Confirmed this session from a primary source or by running it | Publish normally |
| **Recalled** | You believe it from training knowledge but did not confirm | Fetch the docs and confirm, or mark it |
| **Unknown** | You are not sure | Do not write it. Or write it explicitly as an open question |

The failure is always moving something from *Recalled* into *Verified* without doing the work.

## 2. Primary source priority

1. **Official documentation** — fetch it with the web tool. Do not guess the URL from memory;
   fetch the docs root or search.
2. **The code itself** — read the source, the type stubs, the `--help` output, the schema.
   This beats documentation when they disagree.
3. **Execute it** — the strongest possible verification. Run the command, read the real output.
4. **Release notes / changelog** — for version-specific behaviour and deprecations.
5. **Authoritative secondary** — conference talks, official blog posts. Label as secondary.

## 3. Things you must NEVER invent

These are the specific items readers copy-paste, and the specific items that break:

- Function, method, or class names
- CLI flags and their short forms
- Configuration keys and environment variable names
- Version numbers (including "requires X or later" claims)
- Default values
- File paths that you have not seen
- Error messages and stack traces
- Benchmark numbers, latency figures, percentages, user counts
- API endpoints and HTTP methods
- Dependency names and their install commands

**If a code block contains a name you cannot verify, the code block does not ship.**

## 4. Handling fast-moving libraries

LLM libraries change APIs frequently. Hugging Face, LangChain, OpenAI SDKs, vLLM, Ollama,
and every major cloud SDK can have deprecated a pattern that is still the most-copied
tutorial online.

**Rule: for any library, state the version you verified against and check the docs for
deprecations.** If you find the pattern you were about to write is deprecated, use the new
one and note the change for readers who have older code.

## 5. Executing code

Do not publish code you have not run.

```
1. Create a scratch directory (never inside the user's real project)
2. Write each block to its own file, in dependency order
3. Install declared dependencies if needed
4. Run it
5. Capture real output with the actual command shown
6. Paste that output into the page
7. Clean up the scratch directory
```

If execution is genuinely impossible here, mark it:

```
⚠️ Not executed in this environment — treat as illustrative, not verified.
```

That is honest and acceptable. A silently-broken example is not.

## 6. Metrics

**Never invent a performance or scale number.** These are the highest-damage errors because
they are trivially falsifiable by a reader.

Legitimate sources for a number:
- You measured it, and you show how.
- A cited published source, linked.
- A vendor's own documented figure, attributed to the vendor.

Otherwise: remove the number and describe the mechanism qualitatively instead.

Bad: "This reduced latency by 40%."
Good: "Caching the compiled prompt avoids re-parsing on every request. The saving scales with
prompt size; measure it against your own traffic."

## 7. Inline uncertainty markers

Use these rather than guessing:

```markdown
<!-- TODO(verify): confirm this flag in v3 before publishing -->
⚠️ Unverified against current docs.
```

Marker counts above zero in a published page = page is not finished.

## 8. Pre-publish verification sweep

Run these greps over the draft:

```
grep -nE "v?[0-9]+\.[0-9]+" content.md          # every version number
grep -nE "(--|-)[a-z-]{3,}" content.md          # every CLI flag
grep -nE "[0-9]+%" content.md                    # every percentage
grep -nE "[0-9]+x\b|[0-9]+ ?ms|[0-9]+ ?GB" content.md   # every benchmark
grep -nE "TODO\(verify\)|Unverified" content.md  # your own markers
```

For each hit, confirm it. If you cannot confirm it, delete or mark it.
