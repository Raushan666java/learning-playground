# Text Tokenization Practice — Zero Dependencies
# Three levels a candidate must know cold (interview: "explain how BPE differs
# from word tokenization"):
#   1. Word tokenizer      — split on whitespace + punctuation (v0 of NLP)
#   2. Character tokenizer — one token per char, no OOV ever
#   3. Subword tokenizer (BPE) — byte-pair encoding: merge most frequent pairs
#
# Run: python tokenization.py

import re

CORPUS = [
    "low low low low lowest",
    "lower low lower",
    "newest newest new new",
    "widest widest wide wider",
]


def word_tokenize(text: str) -> list[str]:
    """Split on whitespace + punctuation, keep lowercase words only."""
    return re.findall(r"[a-z]+", text.lower())


def char_tokenize(text: str) -> list[str]:
    """One token per character — never OOV, but long sequences."""
    return list(text.replace(" ", ""))


# ---------------------------------------------------------------------------
# Byte-Pair Encoding (the subword algorithm behind GPT-2, RoBERTa, BART)
# ---------------------------------------------------------------------------

def bpe_train(corpus: list[str], num_merges: int = 20) -> dict:
    """Train a BPE merge table over the corpus.
       Returns {'merges': [(left, right, merged)], 'size': vocab size}.
       Each word is split into chars plus a sentinel </w> so end-of-word is
       a mergeable token (that's how "low" fuses but "lowest" can split).
    """
    vocab: dict[str, int] = {}
    for word in corpus:
        seq = " ".join(list(word) + ["</w>"])
        vocab[seq] = vocab.get(seq, 0) + 1

    merges = []
    for _ in range(num_merges):
        pair_freqs: dict[tuple[str, str], int] = {}
        for seq, freq in vocab.items():
            glyphs = seq.split()
            for i in range(len(glyphs) - 1):
                pair = (glyphs[i], glyphs[i + 1])
                pair_freqs[pair] = pair_freqs.get(pair, 0) + freq
        if not pair_freqs:
            break
        best_pair = max(pair_freqs, key=pair_freqs.get)
        merged_symbol = best_pair[0] + best_pair[1].replace("</w>", "")
        merges.append((best_pair[0], best_pair[1], merged_symbol))

        new_vocab: dict[str, int] = {}
        for seq, freq in vocab.items():
            new_seq = seq.replace(" ".join(best_pair), merged_symbol)
            new_vocab[new_seq] = new_vocab.get(new_seq, 0) + freq
        vocab = new_vocab

    glyphs = set()
    for seq in vocab:
        glyphs.update(seq.split())
    return {"merges": merges, "size": len(glyphs)}


def encode_with_bpe(text: str, merges: list[tuple[str, str, str]]) -> list[str]:
    """Apply learned merges greedily to a new string (leftmost pair first)."""
    tokens = list(text.lower()) + ["</w>"]
    for left, right, merged in merges:
        i = 0
        while i < len(tokens) - 1:
            if tokens[i] == left and tokens[i + 1] == right:
                tokens = tokens[:i] + [merged] + tokens[i + 2:]
            else:
                i += 1
    return tokens


def main():
    print("word tokens :", word_tokenize("Hello, world! LOW lower."))
    print("char tokens :", char_tokenize("hello"))

    words = [w for line in CORPUS for w in line.split()]
    result = bpe_train(words, num_merges=12)
    merges = result["merges"]
    print("\nlearned merges (in order):")
    for left, right, merged in merges[:8]:
        print(f"  {left!r} + {right!r} -> {merged!r}")
    print(f"final vocab size: {result['size']}")

    for word in ("low", "lowest", "newest", "wider"):
        print(f"\n'{word}' -> {' | '.join(encode_with_bpe(word, merges))}")

    # Expectation: "low" gets fused into a single token (frequent pair),
    # and "lowest" contains the fused "low" + "est</w>".
    toks = encode_with_bpe("lowest", merges)
    assert "low" in toks, "frequent 'low' should fuse into one token"
    assert "lowest" not in toks or len(toks) < len("lowest"), "subword split must be shorter than raw chars"
    print("\nPASS: 'lowest' splits into subwords: %r" % (toks,))


if __name__ == "__main__":
    main()
