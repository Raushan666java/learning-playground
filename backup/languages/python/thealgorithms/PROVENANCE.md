# TheAlgorithms/Python — vendored reference copy

This folder is a **read-only snapshot** of a third-party repository. It is not
your code, and nothing here should be edited.

| | |
|---|---|
| Source | https://github.com/TheAlgorithms/Python |
| Commit | `30507bbe41397065728167fb09aa820f9fce8dc7` |
| Snapshot date | 2026-11-11 |
| Licence | MIT (see `LICENSE.md`, kept unmodified) |
| Size | ~1,737 files, ~15 MB |

---

## Why it is here

It is a lookup library for interview preparation, not a course. When a problem
needs a heap, a trie, a union-find, or Dijkstra, read a working implementation
here instead of guessing at one.

What it will **not** do: teach you to build AI products. There is no LLM
engineering, RAG, agents, evaluation, or deployment in this repository. Those
live in `08-genai-llm/`, `11-llms/`, `12-rag/`, `13-agents/`.

---

## How to use it without wasting time

1. **Never read it top to bottom.** It is 1,737 files of disconnected topics.
2. **Search, do not browse.** From the repo root:

   ```powershell
   # find an implementation
   Get-ChildItem languages/python/thealgorithms -Recurse -Filter *dijkstra* |
       Select-Object FullName

   # find every file that mentions a pattern
   Select-String -Path "languages/python/thealgorithms\**\*.py" -Pattern "union.find" |
       Select-Object -First 20 Path, LineNumber
   ```

3. **Read for the invariant, not the syntax.** Every good file answers: what
   does this loop guarantee? If the file does not make that obvious, it is a
   bad reference — close it.
4. **Rewrite, do not copy.** Copying teaches nothing and the code style is not
   yours. Read, close the file, write it from memory, run the tests.
5. **Distrust the complexity comments.** They are written by hundreds of
   contributors over a decade. Example: `sorts/merge_sort.py` is labelled
   O(n log n) but uses `pop(0)`, which makes it O(n²). Verify claims by reading
   the code.

---

## Licence obligations

MIT permits copying, modification, and commercial use, provided the copyright
notice and permission notice are included. That is why `LICENSE.md` stays in
this folder.

If you reuse a file in your own project, keep this notice with it. Removing
attribution is the one thing MIT does not allow.

---

## Updating

This is a snapshot, deliberately. It is not a git submodule and it has no `.git`,
so it will not update itself and cannot interfere with your repository's git
history.

To refresh it:

```powershell
# 1. fetch the latest upstream into a scratch folder (outside this repo)
git clone --depth 1 https://github.com/TheAlgorithms/Python.git C:\xampp\htdocs\_refs\TheAlgorithms-Python

# 2. copy over this folder, excluding git internals
robocopy C:\xampp\htdocs\_refs\TheAlgorithms-Python `
         C:\xampp\htdocs\learning-playground\languages\python\thealgorithms `
         /E /XD .git /NFL /NDL /NJH /NJS /NP

# 3. update the commit hash and date in this file
```

Do that at most quarterly. Chasing upstream daily is procrastination with extra
steps.

---

## A note on repo size

This folder is 15 MB and 1,737 files. Your repository already carries ~31,000
files, so it is a 5% increase — acceptable, but it makes clones slower and
searches noisier.

If that ever becomes a problem, the clean fix is a git submodule or a
`.gitignore` entry, not deleting the folder six months from now when you cannot
remember why it is there.
