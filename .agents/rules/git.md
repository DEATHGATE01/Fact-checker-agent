# Git workflow

## Branching
- Work on a branch, never directly on `main`: `feat/<topic>`, `fix/<topic>`, `docs/<topic>`.
- If the repo is brand new, the first commit on `main` may be the scaffold only.

## Commits
- Small, single-purpose commits. One logical change each.
- Format (Conventional Commits): `type(scope): imperative summary`, under 72 chars.
  Types: feat, fix, test, docs, refactor, chore.
  Example: `feat(checker): add number mismatch detection`
- Body (optional) explains why, not what.
- Commit only when tests pass, unless the commit is explicitly a failing test written first (`test:` type, say so in the body).

## Before every commit
1. `git status` and `git diff --staged`. Read what is going in.
2. Run `python -m pytest -q`.
3. Scan staged changes for secrets, tokens, absolute personal paths, and unrelated files.
4. Stage files by name. Avoid `git add .` and `git add -A`.

## Never
- `git push --force`, `git reset --hard`, `git clean -fd`, or history rewrites without explicit approval.
- Commit generated files, `__pycache__`, virtualenvs, `.env`, or large binaries. Keep `.gitignore` current.
- Amend or rebase commits that have been pushed.

## Pushing
- Push only when asked. Before the final submission, confirm the repo is public-safe:
  `git log --stat` shows no secrets and no employer code.
