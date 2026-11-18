# Concept 01 — Tokens: the atom everything is measured in

Track: interview concepts, in dependency order. Next: 02 embeddings.

## The idea

The model reads neither words nor characters. It reads **tokens** — chunks
produced by Byte-Pair Encoding (BPE), an algorithm that learned from the
training corpus which character sequences appear together often.

Rule of BPE: **frequent things become single tokens; rare things split.**

```text
"refund"        -> ["refund"]                      1 token (common word)
"refundable"    -> ["refund", "able"]              2 tokens
"raushan919962" -> ["ra", "ush", "an", "919", "962"]  rare string, splits
```

The tokenizer is a learned lookup table, nothing mystical.

**Interview definition:** "A token is the unit the model reads and bills in —
roughly 4 characters or 0.75 English words — produced by byte-pair encoding
learned from the training corpus."

## Why tokens rule everything (the three reasons)

1. **Billing is in tokens.**
   `cost = (prompt_tokens × in_rate + completion_tokens × out_rate) / 1M`.
   A managed ₹6.75/call is mostly tokens at managed rates plus carrier minutes.

2. **The context window is a token budget.** "128k context" = 128,000 tokens
   ≈ 300 pages of English. It must hold: system prompt + history + retrieved
   chunks + question + answer.

3. **`max_tokens` is a hard stop.** Generation physically stops there,
   mid-sentence if needed. It is a cost cap AND a truncation risk.

## The non-English trap

BPE was learned mostly on English. Devanagari (and other non-Latin scripts)
often tokenize into more tokens per word:

```text
"refund policy"  -> ~3 tokens
"धनवापसी नीति"   -> possibly 6-10 tokens, same meaning
```

Same meaning, 2–4× the bill, and more of the context window consumed. For a
Hindi/Bhojpuri telecalling agent this is the cost model, not trivia: **the
language mix changes the economics even at the same per-token price.**

## Estimating without a tokenizer

- 1 token ≈ 4 characters ≈ ¾ of an English word
- 1,000 tokens ≈ 750 words ≈ 2–3 pages
- A full RAG prompt (system ~200 + 4 chunks ~800 + history ~300 + question
  ~30) ≈ **~1,300 tokens before the model writes anything** — retrieval makes
  every call start expensive.

Exact counts: read `usage.prompt_tokens` from the API response or use
`tiktoken`. Never guess what can be measured.

## The one-paragraph answer (rehearse out loud)

> "Tokens are the atoms of LLM systems: the unit of billing, the unit of the
> context window, and the unit of the output cap. They come from a byte-pair
> encoding learned on mostly English text — common English words are single
> tokens, rare strings split, and non-English scripts like Hindi can cost
> 2–4× more tokens for the same meaning. So when I model cost per call on my
> telecalling platform, the language mix changes the economics, not just the
> API rate."

## Check questions (answer before 02)

1. Why does retrieval make each API call more expensive even though retrieval
   itself is free?
2. Same model, English calls switched to Hindi calls: does cost per call go
   up, down, or stay the same — and why?
