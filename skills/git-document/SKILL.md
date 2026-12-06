---
name: git-document
description: Manage an independent Git document branch and its worktree using the bundled git-docmount tool. Use when the user wants to mount, save, reference, compare, sync, or share documents stored separately from source history. Do not impose a particular document layout or workflow.
---

# Git document storage

Use the bundled tool for document branches that do not share source history. The user or project decides which documents to store and how to organize them. Python 3.12+ and Git are required; no separate installation of the Python package is required.

Resolve the absolute path of this `SKILL.md` from the skill instructions, and use its parent directory as `SKILL_DIR`. Run the bundled CLI through `python3 "$SKILL_DIR/scripts/git_docmount.py"`; do not assume the current working directory is the plugin directory. If `python3` is older than 3.12, select an available Python 3.12+ interpreter.

Pass `--repo` pointing to the target repository and, when needed, `--branch` before the command. The default branch is `docs/store`, mounted at `.docs-store` in the primary worktree. Other branch names determine their mount paths. `mount` and `status` return JSON including the actual path.

```sh
python3 "$SKILL_DIR/scripts/git_docmount.py" --repo /path/to/repo mount
python3 "$SKILL_DIR/scripts/git_docmount.py" --repo /path/to/repo status
python3 "$SKILL_DIR/scripts/git_docmount.py" --repo /path/to/repo --branch agent/inbox mount
```

Use the returned path for document operations. `commit -m` stages **all** changes in that document worktree: inspect status and avoid including unrelated work. `ref PATH` returns an immutable commit and path; `read COMMIT PATH` reads it. `branch NAME`, `diff`, and `merge NAME` provide local proposal operations; they do not create or approve a PR.

`sync` and `push` require a clean mounted worktree and an origin. Sync and merge only fast-forward, and push retains the mount. When branches diverge or uncommitted work exists, inspect the situation; do not force, reset, or automatically rebase. Remote writes require the user's authorization. Use `unmount` when requested or appropriate; it preserves the branch. Run the script with `--help` for its complete CLI.
