# AGENTS.md

Project: **groundedness checker**. Input: a reference text and an AI answer.
Output: a verdict per claim (supported / unsupported / contradicted) with evidence.
Constraints: no paid API, deterministic checks only, public repo, no secrets.

Task brief: `docs/TASK.md` (read it first, plan before coding).

## Commands (keep this section accurate)
- Run: `python -m checker --reference examples/case1_ref.txt --answer examples/case1_ans.txt`
- Test: `python -m pytest -q`
- Both must pass before any commit.

## Always
1. At session start, read `docs/sessions/NOTES.md` (rolling handoff) and the newest file in `docs/sessions/`.
2. Follow the rule files below. Read the one that applies before acting.
3. Propose a short plan and wait for approval before writing code on any task larger than one file.
4. Make the smallest change that works. No new dependencies without asking.
5. Run the tests after every change and report the real output, not a guess.
6. At session end, write the session log and update `NOTES.md`.

## Rule files
- Context management: `.agents/rules/context-management.md`
- Git workflow: `.agents/rules/git.md`
- Session logging: `.agents/rules/session-logging.md`

## Never
- Commit secrets, `.env` files, API keys, or employer/proprietary code.
- Claim something works without running it.
- Rewrite or delete tests to make them pass. If a test is wrong, say so and explain.
- Touch files outside the task scope.

## Definition of done
Runs with one command, has passing tests, README explains the approach and
where the checker is wrong, and the session log is written.
