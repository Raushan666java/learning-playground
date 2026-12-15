#!/usr/bin/env python3
"""Aptitude Drill - timed random quiz generator.

Pulls questions from the markdown banks (quant-100.md, logical-100.md, verbal-100.md),
times each answer, scores you, and flags weak topics.

Usage:
    python aptitude-drill.py                 # 10 mixed questions, 60s each
    python aptitude-drill.py quant           # 10 quant questions
    python aptitude-drill.py logical 15      # 15 logical questions, 45s default
    python aptitude-drill.py verbal --time 30
    python aptitude-drill.py --all           # full 100-question marathon

Time defaults: quant 60s, logical 45s, verbal 30s per question.
"""

import argparse
import random
import re
import sys
import time
from pathlib import Path

BANK_DIR = Path(__file__).resolve().parent

try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stdin.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass
BANKS = {
    "quant": BANK_DIR / "quant-100.md",
    "logical": BANK_DIR / "logical-100.md",
    "verbal": BANK_DIR / "verbal-100.md",
}
DEFAULT_TIMES = {"quant": 60, "logical": 45, "verbal": 30}
TOPIC_RE = re.compile(r"^## Section \d+ \u2014 (.+)$")
Q_RE = re.compile(r"^(\d+)\.\s*\(([EMHX])\)\s*(.*)$")
KEY_START_RE = re.compile(r"^## Answer Key", re.IGNORECASE)
ANSWER_RE = re.compile(r"^(\d+)\.\s*\*\*(.*?)\*\*")


def parse_bank(path):
    """Return {topic: [(qnum, difficulty, question)]} and {qnum: (answer, topic)}."""
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"ERROR: bank not found: {path}")
        sys.exit(1)

    lines = text.splitlines()
    questions, answers, key_started, current_topic = {}, {}, False, "General"

    for line in lines:
        if KEY_START_RE.match(line):
            key_started = True
            continue
        if not key_started:
            tm = TOPIC_RE.match(line)
            if tm:
                current_topic = tm.group(1).strip()
                continue
            qm = Q_RE.match(line)
            if qm:
                num, diff, body = int(qm.group(1)), qm.group(2), qm.group(3).strip()
                questions[num] = (current_topic, diff, body)
        else:
            am = ANSWER_RE.match(line)
            if am:
                num, ans = int(am.group(1)), am.group(2).strip()
                topic = questions.get(num, ("General", "", ""))[0]
                answers[num] = (ans, topic)

    return questions, answers


def normalize(s):
    s = s.lower().strip()
    s = s.replace("\u20b9", "").replace("%", "").replace(",", "")
    s = re.sub(r"[^a-z0-9/ .]", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def check_match(user, answer):
    """Accept a letter (for A)/B)/C) options) or a normalized text match."""
    user_n, ans_n = normalize(user), normalize(answer)
    if not user_n:
        return False
    if user_n == ans_n:
        return True
    letter = re.match(r"^\(?([a-d])\)?$", user.strip().lower())
    ans_letter = re.match(r"^\(?([a-d])\)?", answer.strip().lower())
    if letter and ans_letter and letter.group(1) == ans_letter.group(1):
        return True
    ans_bare = normalize(re.sub(r"^\([a-d]\)\s*", "", answer))
    return user_n == ans_bare


def run_drill(area, count, per_question_time):
    pool = []
    if area == "mixed":
        for a in BANKS:
            questions, answers = parse_bank(BANKS[a])
            for num, (topic, diff, body) in questions.items():
                pool.append((a, num, topic, diff, body, answers.get(num, ("", ""))[0]))
    else:
        questions, answers = parse_bank(BANKS[area])
        for num, (topic, diff, body) in questions.items():
            pool.append((area, num, topic, diff, body, answers.get(num, ("", ""))[0]))
    pool = random.sample(pool, min(count, len(pool)))

    correct, results = 0, []
    print(f"\n=== {area.upper()} DRILL - {len(pool)} questions - {per_question_time}s each ===\n")

    for idx, (a, num, topic, diff, body, answer) in enumerate(pool, 1):
        print(f"Q{idx} [{topic} | {diff}] {body}")
        start = time.time()
        try:
            user = input("Your answer: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nDrill aborted.")
            return
        elapsed = time.time() - start
        timed_out = elapsed > per_question_time
        ok = check_match(user, answer)
        if ok:
            correct += 1
            status = "CORRECT"
        else:
            status = "WRONG"
        print(f"  -> {status} | correct: {answer} | took {elapsed:.1f}s {'[TOO SLOW]' if timed_out else ''}")
        results.append((topic, ok, timed_out))

    score = 100.0 * correct / len(pool)
    print(f"\n=== SCORE: {correct}/{len(pool)} = {score:.0f}% ===")

    per_topic = {}
    for topic, ok, _ in results:
        per_topic.setdefault(topic, [0, 0])
        per_topic[topic][0] += ok
        per_topic[topic][1] += 1
    print("\nPer-topic accuracy (topics below 70% are your weak spots):")
    for topic, (c, n) in sorted(per_topic.items(), key=lambda kv: kv[1][0] / kv[1][1]):
        pct = 100.0 * c / n
        flag = "  <-- WEAK, re-drill this topic" if pct < 70 else ""
        print(f"  {topic:<40} {c}/{n} = {pct:.0f}%{flag}")

    slow = sum(1 for _, _, t in results if t)
    print(f"\nTime pressure: {slow}/{len(pool)} questions answered over the time limit")
    if score >= 80:
        print("Ready: take a full mock next.")
    elif score >= 70:
        print("Good: re-drill the weak topics above, then retake.")
    else:
        print("Rebuild: re-read the theory files for the weak topics first.")


def main():
    parser = argparse.ArgumentParser(description="Aptitude timed drill generator")
    parser.add_argument("area", nargs="?", default="mixed", choices=["quant", "logical", "verbal", "mixed"],
                        help="bank to drill (default: mixed)")
    parser.add_argument("count", nargs="?", type=int, default=10, help="number of questions (default: 10)")
    parser.add_argument("--time", type=int, default=None, help="seconds per question (overrides default)")
    parser.add_argument("--all", action="store_true", help="drill all questions in the bank")
    args = parser.parse_args()

    count = 100 if args.all else args.count
    time_limit = args.time or DEFAULT_TIMES.get(args.area if args.area != "mixed" else "quant", 60)
    run_drill(args.area, count, time_limit)


if __name__ == "__main__":
    main()
