import sqlite3
import os

DB = os.path.join(os.path.dirname(__file__), "study.db")
today = "2026-09-22"

db = sqlite3.connect(DB)
c = db.cursor()

py = 2
dsa = 3

lessons = [
    (py, "trees - DFS/BFS",
     "Node=value+left+right; DFS recursion (inorder on BST = sorted); BFS deque; height=1+max(children)",
     1, today),
    (py, "collections module",
     "Counter(missing=0), defaultdict(auto-value), deque(O(1)/maxlen), namedtuple",
     1, today),
    (py, "OOP",
     "self=the-object; inheritance via (Parent); super(); __str__=__toString",
     1, today),
    (py, "exceptions",
     "raise/except/else/finally; str(e); catch-expected-be-loud",
     1, today),
    (py, "recursion",
     "base case + smaller call; factorial(4)=24; RecursionError",
     1, today),
    (py, "stack + queue",
     "LIFO stack=list; FIFO queue=deque; balanced-brackets pattern",
     1, today),
]
c.executemany(
    "INSERT INTO lessons (subject_id,title,summary,completed,date) "
    "VALUES (?,?,?,?,?)", lessons)

skills = [
    (py, "collections module", "mastered"),
    (py, "OOP fundamentals", "mastered"),
    (py, "exceptions + try/except", "mastered"),
    (py, "recursion fundamentals", "mastered"),
    (py, "stack + queue", "learning"),
    (py, "six data structures", "mastered"),
]
for sid, name, st in skills:
    c.execute("INSERT OR IGNORE INTO skills (subject_id,name,status) VALUES (?,?,?)",
              (sid, name, "learning"))
    c.execute("UPDATE skills SET status=? WHERE name=?", (st, name))

db.commit()
print("Synced today's session into DB")
db.close()