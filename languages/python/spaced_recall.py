"""
Spaced Recall Helper
Run BEFORE each lesson to pull old knowledge into working memory.
The order matters: WRITE your answer first, then press Enter to reveal.

Usage (in a lesson file):
    from spaced_recall import recall
    recall(1, "What does 'w' mode do to a file?", "Truncates/overwrites the whole file")

Rule: never peek before answering. Struggle now = remember at interview.
"""


def recall(num, question, answer):
    print()
    print(f"  ~ RECALL Q{num} ~  {question}")
    input("      Your answer first -> press Enter to check: ")
    print(f"      ANSWER: {answer}")


def recall_group(title, pairs):
    print()
    print("=" * 60)
    print(f"SPACED RECALL WARM-UP: {title}")
    print("=" * 60)
    for i, (q, a) in enumerate(pairs, 1):
        recall(i, q, a)
    print()


if __name__ == "__main__":
    recall_group(
        "demo",
        [
            ("1 + 1 = ?", "2"),
            ("Which operator compares values?", "=="),
        ],
    )