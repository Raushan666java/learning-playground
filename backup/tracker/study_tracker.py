"""
tracker/study_tracker.py — Personal Study Database (SQLite)

Stores ALL revision data from interactive learning sessions.
Run:  python tracker/study_tracker.py

Tables:
  subjects           — topics (Interview English, Python Basics, DSA)
  lessons            — one row per session lesson completed
  skills             — individual skill mastery status
  practice_questions — the practice bank (with correct answers)
  answer_logs        — your answers over time (for progression)
  drill_log          — daily drill completion (English + code)

Seed:  Day 01 data (2026-09-15) is inserted on first run.
"""

import sqlite3
import os
import sys

DB_PATH = os.path.join(os.path.dirname(__file__), "study.db")


# ------------------------------------------------------------------
# Schema
# ------------------------------------------------------------------

SCHEMA = """
CREATE TABLE IF NOT EXISTS subjects (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    name        TEXT NOT NULL UNIQUE,
    description TEXT
);

CREATE TABLE IF NOT EXISTS lessons (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    subject_id  INTEGER NOT NULL REFERENCES subjects(id),
    title       TEXT NOT NULL,
    summary     TEXT,
    completed   INTEGER NOT NULL DEFAULT 0,
    date        TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS skills (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    subject_id  INTEGER NOT NULL REFERENCES subjects(id),
    name        TEXT NOT NULL,
    status      TEXT NOT NULL DEFAULT 'learning',   -- new | learning | mastered
    UNIQUE(subject_id, name)
);

CREATE TABLE IF NOT EXISTS practice_questions (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    subject_id  INTEGER NOT NULL REFERENCES subjects(id),
    question    TEXT NOT NULL,
    answer      TEXT NOT NULL,
    difficulty  TEXT NOT NULL DEFAULT 'easy',       -- easy | medium | hard
    created     TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS answer_logs (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    question_id INTEGER NOT NULL REFERENCES practice_questions(id),
    user_answer TEXT,
    correct     INTEGER NOT NULL DEFAULT 0,
    date        TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS drill_log (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    date            TEXT NOT NULL UNIQUE,
    english_drill   INTEGER NOT NULL DEFAULT 0,   -- 1 = done
    python_lines    INTEGER NOT NULL DEFAULT 0,
    dsa_trace       TEXT
);
"""


# ------------------------------------------------------------------
# Seed data — everything learned on Day 01 (2026-09-15)
# ------------------------------------------------------------------

def seed(conn):
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM lessons")
    if cur.fetchone()[0] > 0:
        return

    print("Seeding Day 01 data...")

    # subjects
    cur.execute("INSERT INTO subjects (name, description) VALUES (?, ?)",
                ("Interview English",
                 "English conversation confidence, 3-line formula, memorized answers"))
    cur.execute("INSERT INTO subjects (name, description) VALUES (?, ?)",
                ("Python Basics",
                 "f-strings, comprehensions, dicts, functions, word-count pattern"))
    cur.execute("INSERT INTO subjects (name, description) VALUES (?, ?)",
                ("DSA",
                 "Two Sum, Two-Pointer, Anagrams"))

    eng_id, py_id, dsa_id = cur.execute(
        "SELECT id FROM subjects ORDER BY id").fetchall()
    eng_id, py_id, dsa_id = eng_id[0], py_id[0], dsa_id[0]

    # lessons
    lessons = [
        (eng_id, "3-Line Answer Formula",
         "What/How/Result structure for every answer", 1, "2026-09-15"),
        (eng_id, "Tell Me About Yourself",
         "Memorized answer: full-stack dev → AI transition", 1, "2026-09-15"),
        (eng_id, "Why Should We Hire You",
         "Proof beats claims: production AI telecalling agent", 1, "2026-09-15"),
        (eng_id, "Graceful I Don't Know",
         "3-step form; kv-cache reasoning was correct", 1, "2026-09-15"),
        (py_id, "Strings + Numbers -> f-strings",
         "TypeError fix; f-string with expression", 1, "2026-09-15"),
        (py_id, "List Comprehensions",
         "transform / filter / both — [expr for x in L if cond]", 1, "2026-09-15"),
        (py_id, "Dict Traps",
         "KeyError vs .get(); quoted keys; no dot-access", 1, "2026-09-15"),
        (py_id, "Word-Count Pattern",
         "counts[w] = counts.get(w,0)+1; max(key=counts.get)", 1, "2026-09-15"),
        (dsa_id, "Two Sum",
         "dict + 'who completes me'; O(n) time/space; indices version", 1, "2026-09-15"),
        (dsa_id, "Two-Pointer",
         "sorted only; too small->L right, too big->R left", 1, "2026-09-15"),
        (dsa_id, "Anagrams",
         "counter(s); s.lower(); strip spaces; sorted-key grouping", 1, "2026-09-15"),
    ]
    cur.executemany(
        "INSERT INTO lessons (subject_id, title, summary, completed, date) "
        "VALUES (?, ?, ?, ?, ?)", lessons)

    # skills
    skills = [
        (eng_id, "3-line formula", "mastered"),
        (eng_id, "memorized answers", "mastered"),
        (eng_id, "graceful don't-know", "mastered"),
        (eng_id, "fluent speaking", "learning"),
        (py_id, "f-strings", "mastered"),
        (py_id, "list comprehensions", "mastered"),
        (py_id, "dict .get + traps", "mastered"),
        (py_id, "functions + defaults", "mastered"),
        (py_id, "operators & precedence", "mastered"),
        (py_id, "loops & range()", "mastered"),
        (py_id, "palindromes", "mastered"),
        (dsa_id, "Two Sum (dict)", "mastered"),
        (dsa_id, "Two-Pointer", "mastered"),
        (dsa_id, "Anagram grouping", "mastered"),
        (dsa_id, "time/space complexity talk", "mastered"),
    ]
    cur.executemany(
        "INSERT INTO skills (subject_id, name, status) VALUES (?, ?, ?)",
        skills)

    # practice questions (with answers)
    questions = [
        (py_id, "f-string: age=26 -> 'Raushan is 26 years old'",
         'print(f"{name} is {age} years old")', "easy", "2026-09-15"),
        (py_id, "comprehension: even numbers 1..10",
         "[n for n in range(1,11) if n % 2 == 0]", "easy", "2026-09-15"),
        (py_id, "word counter for 'a b a c a'",
         "counts[w]=counts.get(w,0)+1  -> {'a':3,'b':1,'c':1}", "easy", "2026-09-15"),
        (py_id, "function power(base, exp=2) -> power(3)=9, power(3,3)=27",
         "def power(base, exp=2): return base ** exp", "medium", "2026-09-15"),
        (dsa_id, "Two Sum indices: [2,7,11,15] target=9",
         "(0, 1)", "easy", "2026-09-15"),
        (dsa_id, "Two Sum indices: [3,2,4] target=6",
         "(1, 2)", "easy", "2026-09-15"),
        (dsa_id, "Two-pointer pair: [3,6,10,15,21] target=16",
         "(6, 10)", "medium", "2026-09-15"),
        (dsa_id, "Anagram group keys for [eat, tea, bat, tab, ate]",
         "keys: aet(aet-aet), abt(abt-abt); groups [[eat,tea,ate],[bat,tab]]",
         "medium", "2026-09-15"),
        (eng_id, "Why should we hire you? (proof answer)",
         "production AI telecalling agent + fast learner, not 'smart worker'",
         "easy", "2026-09-15"),
        (eng_id, "What is RAG (open-book exam analogy)",
         "reads your documents first then answers; less hallucination, cheaper",
         "easy", "2026-09-15"),
        (dsa_id, "Sliding window (k=2) max sum in [4,1,9,3]",
         "12, pair [9,3] — slide: 5-4+9=10 then 10-1+3=12", "medium", "2026-09-15"),
        (dsa_id, "Kadane max subarray of [3,-2,5]",
         "6 — whole array; running 3→1→6", "medium", "2026-09-15"),
        (dsa_id, "Kadane max subarray of [-2,1,-3,4,-1,2,1,-5,4]",
         "6 — subarray [4,-1,2,1]", "hard", "2026-09-15"),
    ]
    cur.executemany(
        "INSERT INTO practice_questions "
        "(subject_id, question, answer, difficulty, created) "
        "VALUES (?, ?, ?, ?, ?)", questions)

    # today's drill log
    cur.execute("INSERT INTO drill_log (date, english_drill, python_lines, dsa_trace) "
                "VALUES ('2026-09-15', 1, 1, 'two-sum + anagram traces done')")

    conn.commit()


# ------------------------------------------------------------------
# Query helpers
# ------------------------------------------------------------------

def count(conn, sql, params=()):
    return conn.execute(sql, params).fetchone()[0]


def show_dashboard(conn):
    print("\n================== STUDY DASHBOARD ==================")
    print(f"Subjects        : {count(conn, 'SELECT COUNT(*) FROM subjects')}")
    print(f"Completed lessons: {count(conn, 'SELECT COUNT(*) FROM lessons WHERE completed=1')}")
    print(f"Mastered skills : {count(conn, 'SELECT COUNT(*) FROM skills WHERE status=?', ('mastered',))}")
    print(f"Practice Qs     : {count(conn, 'SELECT COUNT(*) FROM practice_questions')}")
    print(f"Answers logged  : {count(conn, 'SELECT COUNT(*) FROM answer_logs')}")
    print("-----------------------------------------------------")

    print("\nSubjects & lessons:")
    for subject_id, name in conn.execute("SELECT id, name FROM subjects"):
        n = count(conn, f"SELECT COUNT(*) FROM lessons WHERE subject_id={subject_id} AND completed=1")
        m = count(conn, f"SELECT COUNT(*) FROM skills WHERE subject_id={subject_id} AND status='mastered'")
        print(f"  {name}: {n} lessons done, {m} skills mastered")

    print("\nSkills still learning:")
    for name, status in conn.execute(
            "SELECT name, status FROM skills WHERE status != 'mastered'"):
        print(f"  {name} [{status}]")

    print("\nOpen practice questions (answer these next):")
    for qid, subj, q, diff in conn.execute(
            "SELECT pq.id, s.name, pq.question, pq.difficulty "
            "FROM practice_questions pq JOIN subjects s ON s.id = pq.subject_id "
            "WHERE pq.id NOT IN (SELECT question_id FROM answer_logs) "
            "ORDER BY pq.difficulty, pq.id"):
        print(f"  [{diff}] ({subj}) Q{qid}: {q}")


def log_answer(conn, question_id, user_answer, correct):
    conn.execute("INSERT INTO answer_logs (question_id, user_answer, correct, date) "
                 "VALUES (?, ?, ?, ?)",
                 (question_id, user_answer, int(correct), "2026-09-15"))
    conn.commit()
    print(f"Logged answer for Q{question_id}: {'correct' if correct else 'wrong'}")


def mark_skill(conn, name, status):
    conn.execute("UPDATE skills SET status=? WHERE name=?", (status, name))
    conn.commit()
    print(f"Skill '{name}' -> {status}")


def show_answers(conn):
    print("\nAnswer history:")
    rows = conn.execute(
        "SELECT ss.date, sub.name, pq.question, ss.correct "
        "FROM answer_logs ss "
        "JOIN practice_questions pq ON pq.id = ss.question_id "
        "JOIN subjects sub ON sub.id = pq.subject_id "
        "ORDER BY ss.date").fetchall()
    for date, subj, q, correct in rows:
        print(f"  [{date}] ({subj}) {'OK ' if correct else 'WRONG'} {q}")


# ------------------------------------------------------------------
# CLI
# ------------------------------------------------------------------

def main():
    conn = sqlite3.connect(DB_PATH)
    conn.executescript(SCHEMA)
    seed(conn)

    if len(sys.argv) == 1:
        show_dashboard(conn)
    else:
        cmd = sys.argv[1]
        if cmd == "answers":
            show_answers(conn)
        elif cmd == "log" and len(sys.argv) >= 5:
            log_answer(conn, int(sys.argv[2]), sys.argv[3], sys.argv[4] == "1")
        elif cmd == "skill" and len(sys.argv) >= 4:
            mark_skill(conn, sys.argv[2], sys.argv[3])
        else:
            print("Usage: python study_tracker.py [answers | log <qid> <ans> <0|1> | "
                  "skill <name> <new|learning|mastered>]")
    conn.close()


if __name__ == "__main__":
    main()