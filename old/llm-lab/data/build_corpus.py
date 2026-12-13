"""Step 1 - COLLECT DATA: build a small, self-contained training corpus.

A real project pulls text from the web/HuggingFace. Here we SYNTHESIZE a
dataset so the lab is 100% reproducible offline. The corpus is a mix of
interview-style Q&A from the placement course, so the tiny GPT learns
English-ish structure with a technical flavour.

Run:  python data/build_corpus.py   ->  writes data/input.txt
"""

from __future__ import annotations

import pathlib
import random

random.seed(7)

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "input.txt"

SEED_SENTENCES = [
    "What is attention and why does it matter? Attention weighs how much each earlier word matters for the next word.",
    "What is a transformer? A transformer is a network built from attention layers and feed-forward layers.",
    "What is a token? A token is a small unit of text like a word or a sub-word.",
    "What is next-token prediction? The model sees words and predicts the next word.",
    "How does training work? We minimise cross-entropy loss with an optimizer like AdamW.",
    "What is a loss function? The loss measures how wrong the prediction is.",
    "What is overfitting? The model memorises training data but fails new data.",
    "How do we fix overfitting? Use a validation split and stop early.",
    "What is fine-tuning? We take a pre-trained model and train it more on new data.",
    "What is LoRA? LoRA freezes the big model and trains small low-rank matrices.",
    "What is an embedding? An embedding is a vector that represents a token.",
    "What is softmax? Softmax turns numbers into probabilities that add to one.",
    "Why do we use a GPU? GPUs do many small matrix multiplications in parallel.",
    "What is temperature? Temperature changes how creative the sampling is.",
    "What is top-k sampling? We only sample from the k most likely tokens.",
    "What is a vector database? It stores embeddings so we can search by meaning.",
]

TOPICS = {
    "ml basics": [
        "Models learn patterns from data.",
        "The training loop is forward, loss, backward, step.",
        "Validation data is data the model never trained on.",
        "Accuracy is not enough; watch precision and recall too.",
        "Features are the inputs a model looks at.",
        "A dataset has features and possibly labels.",
    ],
    "dsa for coding": [
        "An array is a fixed-size list of items.",
        "A binary search needs a sorted array.",
        "Big O describes how work grows with input size.",
        "A stack is last in, first out.",
        "A queue is first in, first out.",
        "A hash table gives lookups in average O(1).",
        "Recursion is a function calling itself.",
    ],
    "cloud": [
        "Docker packages code with its environment.",
        "A container is lighter than a virtual machine.",
        "Kubernetes schedules containers across servers.",
        "An API endpoint accepts a request and returns data.",
        "FastAPI builds APIs quickly with Python.",
    ],
    "python": [
        "Python lists can hold mixed types.",
        "A dictionary maps keys to values.",
        "A generator yields values lazily.",
        "Scope decides which names a function can see.",
    ],
}

INTROS = [
    "An interviewer asked:",
    "A learners asked:",
    "Interviewer asked the candidate:",
]

STYLE = [
    "Explain it simply, please.",
    "Give a one-line answer.",
    "Highlight the key idea.",
    "Relate it to a real-world analogy.",
]

def make_line(topic: str, text: str) -> str:
    intro = random.choice(INTROS)
    style = random.choice(STYLE)
    return f"{intro} '{text}' - {style}\n"

def build() -> str:
    lines: list[str] = []
    # Interview Q&A blocks (focus the corpus on course themes).
    for q in SEED_SENTENCES:
        lines.append(make_line("interview", q))
    for topic, items in TOPICS.items():
        for item in items:
            lines.append(make_line(topic, item))
    # Add a small Shakespeare-style section so the model sees varied rhythm.
    poetry = [
        "The early bird catches the worm on a quiet morning.",
        "All that glitters is not gold, yet men still chase it.",
        "A rolling stone gathers no moss, and gathers dust apace.",
        "A stitch in time saves nine, so mend the cloth today.",
    ]
    for p in poetry:
        lines.append(f"In the text of the old book it was written: {p}\n")
    # Repeat with shuffles a few times for a bigger, structured dataset.
    random.shuffle(lines)
    corpus: list[str] = []
    for _ in range(6):
        blocks = lines[:]
        random.shuffle(blocks)
        corpus.extend(blocks)
    random.shuffle(corpus)
    return "".join(corpus)

def main() -> None:
    text = build()
    OUT.write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} chars, {len(text.splitlines())} lines -> {OUT}")

if __name__ == "__main__":
    main()