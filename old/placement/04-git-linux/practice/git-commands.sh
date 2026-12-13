#!/bin/bash
# Git command sequence practice
# Run step by step in a fresh directory: mkdir demo && cd demo && bash ../git-commands.sh

set -e

echo "=== 1. Initialize Repository ==="
git init
git config user.name "AI Engineer"
git config user.email "engineer@example.com"

echo "=== 2. First Commit ==="
echo "# My Project" > README.md
echo "node_modules/" > .gitignore
git add README.md .gitignore
git commit -m "Initial commit: project setup"

echo "=== 3. Feature Branch & Commits ==="
git checkout -b feature/llm-integration
echo 'OPENAI_API_KEY="sk-..."' > .env.example
echo "from openai import OpenAI" > client.py
git add .env.example client.py
git commit -m "Add LLM client boilerplate"
echo "def query_llm(prompt): return 'response'" >> client.py
git add client.py
git commit -m "Implement query_llm function"

echo "=== 4. Merge Feature Branch ==="
git checkout main
git merge feature/llm-integration --no-ff -m "Merge feature: LLM integration"

echo "=== 5. Rebase Practice ==="
git checkout -b refactor/utils
echo "def read_file(path): pass" > utils.py
git add utils.py
git commit -m "Add file utilities"
git checkout main
echo "CHANGELOG.md" >> .gitignore
git add .gitignore
git commit -m "Update gitignore"
git checkout refactor/utils
git rebase main
git checkout main
git merge refactor/utils --ff-only

echo "=== 6. Tag the Release ==="
git tag -a v1.0.0 -m "First stable release"

echo "=== 7. View History ==="
git log --oneline --graph --all --decorate

echo ""
echo "Done! Try: git branch -a, git tag -l, git log --oneline"
