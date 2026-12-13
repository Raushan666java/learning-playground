# Retrieval Lab

A RAG retrieval pipeline you can defend line by line, with no API key, no
network, and no framework. 35 tests.

    python -X utf8 -m retrieval.evaluate     # the benchmark table
    python -m pytest test_retrieval.py -q    # the claims, checked

---

## Why this lab exists

Every RAG project you have seen is a tutorial that calls a vector store and
prints an answer. None of them can answer these questions:

- What happens to a table that is split across two chunks?
- Why did the retriever return the wrong document, and which knob fixes it?
- Is retrieval actually working, or does it just look like it is?
- When does adding a reranker beat raising top-k?

You are going to answer all four with measurements, because that is what the
interview round is testing. Anyone can chain `LangChain`. Very few candidates
can say "recall was 0.93 and the missing question was a morphological mismatch,
so I added BM25 and it went to 1.00."

---

## The shape of it

```
corpus.py    4 documents, 11 pages, each written to break a different assumption
chunking.py  three strategies, each fixing the previous one's bug
bm25.py      keyword ranking from scratch - IDF, length normalisation, saturation
vector.py    feature-hashed embeddings, cosine, brute-force index
hybrid.py    Reciprocal Rank Fusion over both rankers
evaluate.py  14 labelled questions, Recall@k and MRR
```

The corpus is not filler. It is adversarial on purpose:

| document | why it is here |
|---|---|
| `refund-policy` | prose. Chunking is easy, retrieval should work. The control. |
| `api-reference` | error codes (`E4021`) and a rate-limit table. Dense retrieval fails here. |
| `product-spec` | a capacity table, and a chunking recommendation. Self-referential. |
| `escalation` | names and job titles. Exact-token matching is the only thing that works. |

---

## Lesson 1 — Chunking is a trade, not a setting

Every article says "chunk size 1000, overlap 200". Nobody says what you bought
and what you paid.

**`chunk_fixed(size=1000)`** cuts every page at a character offset.

The bug: a sentence straddling the cut exists in *neither* chunk. Half ends
chunk 1, half starts chunk 2. Ask a question about that sentence and no chunk
can answer it. This is not theoretical — the test
`test_fixed_chunking_can_split_a_sentence_in_half` constructs the exact failure
and asserts the sentence appears in no chunk at all.

Second bug: a table is cut at an arbitrary character. The header row lands in
one chunk, the numbers in another. The numbers become meaningless because the
columns they belong to are gone.

**`chunk_overlapping(size=1000, overlap=200)`** fixes the boundary bug by
repeating the last 200 characters at the start of the next chunk.

It pays for that with two new problems:

1. Storage grows by `overlap / size`. At 20% you store 20% more text, and you
   pay for 20% more embeddings.
2. Adjacent chunks now share text, so the same passage can appear twice in your
   top-k. Your context budget is halved and the model sees the same paragraph
   twice. `deduplicate()` exists because almost nobody does this, and it is
   visible in the benchmark: the overlapping strategy produces 54 chunks where
   structural produces 27, for identical recall.

**`chunk_structural(max_chars=1000)`** splits on paragraph boundaries
(`\n\s*\n`), then packs paragraphs up to the cap, then hard-cuts anything that
still does not fit.

This is what stops a table from being split, because a table is a paragraph.
But be honest about the remaining limitation: a paragraph longer than the cap
is still cut, and a table wider than the cap still splits. The real fix for
tables is to extract them as rows instead of as text, which is a different
project with a different cost.

### The chunking question in an interview

> "How did you choose your chunk size?"

Bad answer: "1000 characters, 200 overlap, it's the standard."

Good answer: "I measured. At 300 characters my 11-page corpus produced 27
structural chunks and recall@4 was 0.93. Fixed-size chunking on the same corpus
produced 22 chunks and the same 0.93 recall, but it broke sentences at page
boundaries that I could demonstrate. Overlapping produced 54 chunks — twice the
storage — for no recall gain, and required deduplication before building the
prompt or top-4 could mean two useful passages and two copies. I chose
structural because it keeps tables intact and the extra code was 40 lines."

The number is not the point. The trade you can name is the point.

---

## Lesson 2 — BM25, or: the three lines that beat embeddings on error codes

You are not learning BM25 in order to use it. You are learning it because it
saves you when a user asks about "error E4021" and the embedding model returns
three documents about billing.

BM25 is a keyword ranker. Its score has three ideas in it, and if you can
explain these three you can explain BM25 better than most people who use it
daily.

```
score(q, d) = sum over terms t in q of
                  IDF(t)  *  ( tf * (k1 + 1) ) / ( tf + k1 * (1 - b + b * len(d)/avg_len) )
```

**1. Rare words matter more — `IDF`.**
A term in every document tells you nothing about which document is relevant.
`IDF = log((N - df + 0.5) / (df + 0.5) + 1)`. Note the floor at zero in the
implementation: a term appearing in more than half the corpus gets a negative
raw IDF, which would make it *actively repel* relevant chunks. Flooring it at a
small positive value keeps it neutral instead. `test_bm25_idf_is_never_negative`.

**2. Longer documents contain more words by luck — `b`, length normalisation.**
A 2000-word document matches any query by accident more often than a 200-word
document. `b = 0.75` divides the score by relative document length. Set `b = 0`
and long chunks win everything.

**3. A word repeated 10 times is not 10x as useful — `k1`, saturation.**
The `tf * (k1+1) / (tf + ...)` term means term frequency curve flattens. Set
`k1 = 0` and frequency stops mattering entirely. The default `k1 = 1.5` means
the tenth occurrence adds almost nothing.
`test_bm25_saturation_limits_repetition` asserts a 10x-repeated term scores less
than 3x a single occurrence.

Two implementation details that matter in production:

- **Tokenisation keeps identifiers whole.** `E4021` must tokenise to `e4021`,
  not `e`, `4021`. The regex `[a-z0-9]+(?:[._-][a-z0-9]+)*` does that, and
  `test_tokenize_keeps_error_codes_whole` locks it in. Split the code and you
  lose the only part that carries meaning.
- **BM25 returns nothing for an unmatched query.** It is not a fallback
  retriever, it is a filter. `test_bm25_returns_nothing_for_an_unmatched_query`.

---

## Lesson 3 — Vector search, and what a hashed embedding is honest about

The pipeline is the same for every embedding model ever made:

```
text -> vector -> normalise -> cosine similarity -> top-k
```

`vector.py` uses feature hashing: `blake2b` maps each token to one of 512
buckets, with a sign bit. Unigrams at weight 1.0, bigrams at 0.5. Then L2
normalise.

**This is a lexical vector space.** It captures which words you used, not what
you meant. It is real, used-in-production technique (`scikit-learn`'s
`HashingVectorizer`, Vowpal Wabbit), and it is the right teaching instrument
because it exposes the mechanics without hiding them behind a download.

When you swap in `text-embedding-3-small`, **only `embed()` changes.** `cosine`,
the normalisation, the index, and the top-k are identical. That is why "which
embedding model?" is a much smaller decision than people think, and "how do you
search the vectors?" is a much bigger one.

Three mechanics worth naming out loud:

- **Signed hashing.** Without the sign, two unrelated tokens that collide in the
  same bucket only ever add to each other, biasing scores upward. The sign makes
  collisions cancel on average.
- **Cosine on normalised vectors is a dot product.** That is why production
  vector databases store normalised vectors: one multiply-add per dimension
  instead of a division at the end, which lets them use SIMD.
- **A zero vector must not divide by zero.** `embed("the and of")` returns all
  zeros rather than crashing. `test_empty_text_produces_a_zero_vector_not_an_error`.

And the brute-force index is deliberately not ANN. Brute force is O(n) per query
and fine to ~100k chunks. Above that you move to HNSW or IVF and the trade
changes from "slow" to "approximate": ANN can miss a true nearest neighbour. If
an interviewer asks why you would accept that, the answer is latency and cost,
and you accept a small recall loss for it.

### The failure this lab found

`test_lexical_vectors_miss_morphological_variants`:

```python
index.add("a", "card refunds settle in five days")
index.search("refund", k=1) == []      # nothing
index.search("refunds", k=1)[0].chunk_id == "a"
```

`refund` and `refunds` are different tokens. A lexical vector space cannot know
they are the same word. This surfaced as a real benchmark failure, not a
contrived one: query `"Is a personalised item returnable?"` — the answer page
says *"Customised and made-to-order items are not eligible for return"* — shared
no tokens with the answer, and both retrievers returned the wrong page.

That is the single most useful thing you can learn here. **A retrieval failure
is a vocabulary failure far more often than it is an algorithm failure.**

---

## Lesson 4 — Hybrid retrieval and why RRF, not score averaging

Run both rankers, fuse the rankings.

The obvious approach is to average the scores. It does not work, and the reason
is worth memorising: **BM25 scores and cosine similarities are not on the same
scale.** BM25 can be 14.2. Cosine can be 0.83. Averaging them means whichever
scale happens to be larger wins — and it differs per query, so you cannot tune
it.

Reciprocal Rank Fusion throws the scores away and keeps only the ranks:

```
score(d) = sum over rankers of  1 / (k + rank_of_d)     # k = 60
```

The constant `k = 60` from the original paper damps the influence of the very
top rank, so one ranker cannot dominate on a single lucky hit. It needs no score
calibration, works with any number of rankers, and is one line of arithmetic.
That is why it is the production default.

One implementation detail that separates a real hybrid from a fake one:
**each ranker retrieves a larger candidate pool than the final k** (here 3x,
`pool=20` for `k=4`). Fusing two lists of exactly 4 throws away the signal RRF
exists to capture — that a chunk ranked 8th lexically and 2nd semantically is
interesting.

---

## Lesson 5 — The benchmark, and how to read it

Ground truth is `(doc_id, page)`, not chunk id, because chunk ids change when
you change chunking strategy and you want to compare strategies. Page-level
ground truth survives that.

**Recall@k** — did the correct page appear anywhere in the top k? This is the
metric that matters for RAG: a chunk that is not retrieved can never be used to
answer, no matter how good the generator is.

**MRR** — the mean of `1/rank` of the first correct hit. Rewards putting the
right page first. Two systems can both have recall 1.0 and very different MRR,
and the one with lower MRR burns more context tokens per query.

Results at `size=300`, 14 questions:

```
strategy=structural  chunks=27   Recall@4   MRR
lexical (BM25)                       0.93   0.89
vector (hashed)                      0.93   0.82
hybrid (RRF)                         0.93   0.89
```

Read this honestly. Three things are true and none of them are "hybrid wins":

1. **Recall is identical at 0.93.** With only 27 chunks and 14 questions, top-4
   already covers 15% of the corpus. The benchmark is too easy to separate the
   retrievers on recall. A benchmark where everything scores the same has taught
   you nothing — say that out loud rather than reporting 0.93 as a success.
2. **MRR separates them.** The lexical vector space has MRR 0.82 against BM25's
   0.89. It puts the right page first less often, because generic words pull it
   toward the wrong document. Query `"What is the maximum upload size?"` returns
   `refund-policy p3` first for the vector retriever, while BM25 correctly
   returns `product-spec p1`. A learned embedding model fixes exactly this.
3. **One question fails for everyone:** `"Is a personalised item returnable?"`
   → truth `refund-policy p3`. Both retrievers return p2, which has higher term
   density but the wrong answer.

The honest next step is not "raise k". It is to find out *why* that question
fails and fix the vocabulary, or add a reranker that sees the question and the
chunk together.

### Chunking comparison, same 14 questions

```
strategy=fixed        chunks=22   recall 0.93   MRR 0.86
strategy=overlapping  chunks=54   recall 0.93   MRR 0.88   (2.5x the storage)
strategy=structural   chunks=27   recall 0.93   MRR 0.89
```

Structural buys the best MRR at a quarter of overlapping's storage. Overlapping
buys nothing here, which is the point: **overlap is insurance against a bug you
can fix directly.**

---

## What to do next (the exercises)

1. **Make the failing question pass without raising k.** Two legitimate routes:
   query expansion (map "personalised" → "customised") or a reranker (score each
   top-20 chunk against the question with a cross-encoder and take the best 4).
   Measure before and after. If recall stays 0.93, you did not fix it.
2. **Break the benchmark on purpose.** Add a question that requires joining two
   pages. Watch recall drop. Explain why in one sentence.
3. **Add stopword-free tokenisation** and measure whether BM25 improves. It
   probably gets slightly worse — some "stopwords" carry position information.
   Measure it rather than assuming.
4. **Replace `embed()` with a real model** (needs `OPENAI_API_KEY`). Only that
   function should change. If you had to touch the index or the cosine function,
   you learned the interface wrong.

---

## The one-paragraph version to memorise

> I build RAG with a measured retrieval layer. Structural chunking on paragraph
> boundaries keeps tables intact; overlapping chunks cost 2.5x storage for no
> recall gain in my tests, so I dropped them. BM25 handles exact tokens like
> error codes, which dense retrieval is bad at; the vector side handles
> paraphrase. I fuse them with Reciprocal Rank Fusion because BM25 and cosine
> scores are not on the same scale and averaging them is untunable. I evaluate
> with Recall@k and MRR against page-level ground truth, which survives chunking
> changes. My last run was 0.93 recall and 0.89 MRR, and I know exactly which
> question fails and why — a lexical mismatch between "personalised" and
> "customised" — which is why the next increment is a reranker, not a bigger k.
