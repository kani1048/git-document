---
name: git-document
description: Manage independent Git document branches and worktrees using the git-docmount CLI. Use when the user wants to mount, save, reference, compare, sync, or share documents stored separately from source history. Do not impose a particular document layout or workflow.
---

# Git document storage

Use the independent `git-docmount` CLI for document branches that do not share source history. The user or project decides which documents to store and how to organize them. Git and Python 3.12+ are required.

## Find or set up the CLI

First use `command -v git-docmount`. If present, use that executable. Otherwise use `${XDG_DATA_HOME:-$HOME/.local/share}/git-docmount/venv/bin/git-docmount` if it exists. Verify the chosen executable with `--help`.

If neither exists, help the user use the plugin without a separate manual installation: check for Python 3.12+ and Git, then create a Python virtual environment at `${XDG_DATA_HOME:-$HOME/.local/share}/git-docmount/venv` and install the CLI from the pinned Git source below. Only create the environment if that path does not already exist; never overwrite an existing directory or modify the user's shell configuration. Installing requires network access and writes to the user's data directory, so follow the execution environment's permission requirements. If setup fails or cannot be authorized, report the error and stop rather than falling back to a different tool.

```sh
python3 -m venv "${XDG_DATA_HOME:-$HOME/.local/share}/git-docmount/venv"
"${XDG_DATA_HOME:-$HOME/.local/share}/git-docmount/venv/bin/python" -m pip install 'git+https://github.com/kani1048/git-document.git@4bd0a86b5124d3981e385f2edd26ca685f0f2399'
```

Use the selected executable as `DOCMOUNT` in the examples below; when it is not on `PATH`, set `DOCMOUNT` to the absolute path of the virtual environment's executable. Do not create a second installation if an executable is already available. This setup is not performed at plugin installation time.

## Use the CLI

Pass `--repo` pointing to the target repository and, when needed, `--branch` before the command. The default branch is `docs/store`, mounted at `.docs-store` in the primary worktree. Other branch names determine their mount paths. `mount` and `status` return JSON including the actual path.

```sh
"$DOCMOUNT" --repo /path/to/repo mount
"$DOCMOUNT" --repo /path/to/repo status
"$DOCMOUNT" --repo /path/to/repo --branch agent/inbox mount
```

Use the returned path for document operations. `commit -m` stages **all** changes in that document worktree: inspect status and avoid including unrelated work. `ref PATH` returns an immutable commit and path; `read COMMIT PATH` reads it. `branch NAME`, `diff`, and `merge NAME` provide local proposal operations; they do not create or approve a PR.

`sync` and `push` require a clean mounted worktree and an origin. Sync and merge only fast-forward, and push retains the mount. When branches diverge or uncommitted work exists, inspect the situation; do not force, reset, or automatically rebase. Remote writes require the user's authorization. Use `unmount` when requested or appropriate; it preserves the branch. Run `"$DOCMOUNT" --help` for the complete CLI.
