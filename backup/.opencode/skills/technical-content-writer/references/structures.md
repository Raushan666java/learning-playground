# STRUCTURES — skeletons for each content type

Each skeleton is followed by a worked example so the shape is unambiguous.

---

## 1. TUTORIAL — "teach me"

Reader is a beginner with no setup. Your job is a guaranteed path to a working result.
**Show one way. Do not offer alternatives. Do not explain the theory yet.**

```markdown
# Build a <specific, small, concrete thing>

## What you'll build
One paragraph + what it looks like when it works.

## Prerequisites
- Exact tool + version
- Anything that must be installed

## Step 1 — <action>
Explanation of what this does (2-3 sentences max).
```bash
<command>
```
Expected output:
```
<real output>
```

## Step 2 — <action>
...

## Step 3 — <action>
...

## What you built
Short paragraph + the full file/working state.

## Next steps
Two or three links.
```

**Worked example — Laravel:**

```markdown
# Build your first Laravel API endpoint

## What you'll build
A GET endpoint that returns a list of products as JSON, with validation.

## Prerequisites
- PHP 8.2 or later — run `php -v`
- Composer — run `composer --version`
- Laravel 11 — `composer create-project laravel/laravel products-api`

## Step 1 — Create the model and migration
Generate both, then open the migration:
```bash
php artisan make:model Product -m
```

## Step 2 — Define the table
Edit the generated migration to add the columns you need:
```php
public function up(): void
{
    Schema::create('products', function (Blueprint $table) {
        $table->id();
        $table->string('name');
        $table->decimal('price', 10, 2);
        $table->timestamps();
    });
}
```

## Step 3 — Run the migration
```bash
php artisan migrate
```
```

---

## 2. HOW-TO GUIDE — "help me do X"

Reader already knows the basics and has one specific goal. Assume competence. No theory.

```markdown
# <Do the specific task>

## Before you start
Only the prerequisites this task genuinely requires. Not a general setup section.

## Step 1 — <action>
...

## Step 2 — <action>
...

## Verify it worked
A command and its real output that proves success.

## Troubleshooting
| Symptom | Cause | Fix |
|---|---|---|
| ... | ... | ... |
```

**Worked example — Docker deploy:**

```markdown
# Deploy a FastAPI app with Docker

## Before you start
- Docker 24 or later — `docker --version`
- An `app/` directory containing `main.py`

## Step 1 — Write the Dockerfile
```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## Step 2 — Build the image
```bash
docker build -t my-api .
```

## Step 3 — Run it
```bash
docker run -p 8000:8000 my-api
```

## Verify it worked
```bash
curl http://localhost:8000/health
```
```
{"status":"ok"}
```

## Troubleshooting
| Symptom | Cause | Fix |
|---|---|---|
| `Connection refused` from outside the container | Bound to localhost inside the container | Pass `--host 0.0.0.0` |
| `ModuleNotFoundError` for your own module | Only `main.py` copied | `COPY . .` |
```

---

## 3. REFERENCE — "tell me the facts"

Reader is at work and needs precision. Dry, complete, no persuasion, no explanation.

Structure follows **the machinery**, not a narrative.

```markdown
# <function/class/module name>

One-line description.

## Signature
```python
def product_except_self(nums: list[int]) -> list[int]
```

## Parameters
| Name | Type | Required | Description |
|---|---|---|---|
| `nums` | `list[int]` | Yes | Input array. May contain negative values. |

## Returns
| Type | Description |
|---|---|
| `list[int]` | Length equals `len(nums)`; `result[i]` is the product of all elements except `nums[i]`. |

## Raises
| Exception | When |
|---|---|
| (none) | — |

## Example
```python
product_except_self([1, 2, 3, 4])   # [24, 12, 8, 6]
product_except_self([-1, 1, 0])     # [0, 0, 9]
```

## Complexity
| | |
|---|---|
| Time | O(n) — two passes |
| Space | O(1) auxiliary — reuses the output array |

## Notes
Division is not used, so this behaves correctly when `nums` contains `0`.
```

---

## 4. EXPLANATION — "help me understand"

Reader wants insight, not steps. This is where trade-offs and history belong.

```markdown
# <The concept>

## The problem it solves
Why does this exist at all? What breaks without it?

## How it works
The mechanism. Diagrams help enormously here.

## A worked example
Trace through one small case by hand.

## Trade-offs
What you gain, what you give up. Be specific and honest.

## Alternatives
Other approaches and when to prefer them.

## Where to read more
Links to primary sources.
```

**Worked example — retrieval-augmented generation:**

```markdown
# Why retrieval-augmented generation exists

## The problem it solves
A language model knows only what was in its training data. It cannot answer
"what did our customer say in March", because that data never existed when the
model was trained. Two options: retrain the model (slow, expensive), or give it
the answer at question time.

## How it works
Split your documents into chunks. Convert each chunk to an embedding vector and
store it. At question time, embed the question too, find the nearest chunks, and
include them in the prompt.

[diagram: question → embedding → similarity search → top-k chunks → prompt → LLM]

## Trade-offs
You gain: answers grounded in your data, with citations, and no retraining.
You give up: latency (a retrieval round trip per query), accuracy that depends
entirely on chunking quality, and a new failure mode where the model ignores the
retrieved context and answers from memory anyway.

## Alternatives
| Approach | Use when |
|---|---|
| RAG | The data changes often and you need citations |
| Fine-tuning | You need behaviour or style to change, not facts |
| Long context | Your corpus fits in the window and you can afford the tokens |
```

---

## 5. ENGINEERING ARTICLE (blog / LinkedIn)

The 10-part arc. Parts 6, 8, and 9 are what separate a professional article from a tutorial
that drifted into blog format.

```markdown
1. **The problem** — a specific, real failure or limitation. Not "why X is important".
2. **Context** — what the system looked like before. Constraints, not history.
3. **The concept** — the idea that resolves the problem.
4. **Architecture** — how the pieces fit. Include a diagram.
5. **Implementation** — the actual code, runnable.
6. **Example** — a realistic input and its real output.
7. **Common mistakes** — what people get wrong, and the symptom it produces.
8. **Production considerations** — cost, latency, scaling, failure modes, monitoring.
9. **Alternatives and trade-offs** — other options and when to pick them.
10. **Conclusion** — only if it adds something. Never just a summary.
```

---

## README structure

```markdown
# <project name>
One sentence: what it does and who it's for.

## Why this exists
Two or three sentences of real motivation.

## Quick start
The shortest path to running it. Under 5 commands.

## How it works
A short architecture explanation + diagram.

## Usage
The most common real invocation, with output.

## Configuration
Table of env vars / config keys with defaults.

## Project layout
```
app/
  services/
tests/
```

## Testing
How to run it, and what the current state is.

## License
```

---

## LinkedIn post structure

Short-form technical post, 150-300 words.

```markdown
Hook: a specific problem or result. Not "Excited to share..."

The problem (2-3 sentences, concrete).

What I built or learned (the substance).

The non-obvious detail — the one thing that surprised you or that most tutorials get wrong.

What I'd do differently.

(End with a specific question, not "thoughts?")
```

**Never** use "Excited to announce", "delighted to share", or "journey". Never claim a result
you did not measure.
