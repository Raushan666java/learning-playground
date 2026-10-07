# ANTI-SLOP RULES — delete-on-sight table

The following patterns are the fingerprints of AI-generated filler. When you see them in a draft,
**delete them**. No negotiation.

| Slop pattern | Fix |
|---|---|
| "In today's rapidly evolving landscape..." / "In today's fast-paced world..." | Delete the sentence. Start with the problem. |
| "Let's dive in!" / "Buckle up!" / "Here we go!" | Delete. |
| Restating the heading as the first sentence | Delete. The heading already did that work. |
| Three bullet points that say the same thing with different words | Keep one. Explain the actual distinction. |
| Long paragraph of prerequisites/context before the actual answer | Move prerequisites to a "Before you start" section at the top, or a footnote. |
| Explaining something the audience obviously knows | Delete it. You don't need to tell a Laravel dev what a controller is. |
| "It depends" without saying on what | Always answer "it depends" with the actual variables: "It depends on X and Y — if X, do A; if Y, do B." |
| Em-dash-heavy prose (two+ dashes in a sentence) | Rewrite as two sentences. |
| "Not only X, but also Y" | Use two sentences. |
| "Furthermore" / "Moreover" / "Additionally" as transition words | Delete. The next sentence should stand on its own. |
| A conclusion that only repeats the intro | Delete the section. Conclusions earn their place only when they add new framing. |
| Symmetric lists — 3 items, all one word, no explanation | Replace with a table that explains the trade-off, or explain the real choice. |
| "Powerful", "robust", "seamless", "cutting-edge", "game-changing", "effortless", "blazing", "rock-solid", "bulletproof", "magical", "delightful", "unlock the power" | Delete. These are marketing words, not engineering words. |
| "Simply", "just", "obviously", "easily" | Delete. They are not explanations and they frustrate readers who are stuck. |
| "As we saw earlier" when "earlier" was far back | Either link to it, or restate the relevant bit briefly. |
| "X is a Y that allows you to Z" (the definition template) | Write "X does Y" instead. |
| "The way this works is..." / "What this does is..." | Cut the meta-commentary. State the fact directly. |

## The length test

> If a section could be deleted and the reader would lose nothing, delete it.

Run this mental check on every paragraph. If removing it changes nothing for a reader who
actually needs to use the thing, it's slop.

## Code-specific slop

| Pattern | Fix |
|---|---|
| Variable names like `data`, `result`, `temp`, `val`, `obj` | Name them for what they hold: `products`, `user_id`, `embedding_vector`. |
| Comments that repeat the code: `// increment i` | Delete. Comments explain *why*, not *what*. |
| Try/catch that swallows the error with no action | Either handle it, or let it bubble. Never `catch {}` silently. |
| `console.log` / `print` left in production code | Delete. |
| Copy-pasted blocks with one variable changed | Extract to a function. |

## Verification

Before publishing, grep for these red flags:

```bash
# Marketing words
grep -inE "powerful|robust|seamless|cutting.edge|game.changing|effortless|blazing|rock.solid|bulletproof|magical|delightful|unlock" content.md

# Filler transitions
grep -inE "furthermore|moreover|additionally|in today|rapidly evolving|fast.paced|dive in|buckle up" content.md

# Self-reference
grep -inE "as we saw|as mentioned|let's (dive|get)" content.md

# Weak words
grep -inE "\b(simply|just|obviously|easily)\b" content.md
```

If any hit returns results, fix them before publishing.