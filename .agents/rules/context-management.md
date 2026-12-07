# Context management

Goal: keep the working context small, current, and recoverable.

## Start of session
- Read `AGENTS.md`, `docs/sessions/NOTES.md`, and the latest session log. Nothing else until needed.
- State in 2-3 lines what the task is and what "done" looks like before touching code.

## While working
- Read files on demand. Do not load the whole repo. Use search (`rg`) to locate, then open only the relevant lines.
- Prefer one task per session. If the topic changes, finish and log, then start fresh.
- Do not paste large files or long command output back into the conversation. Summarise and quote only the relevant lines.
- Write decisions down as they are made (in `NOTES.md`), not at the end. Chat history is not durable; files are.
- If you are unsure of a fact about the code, check the file. Do not rely on memory of earlier turns.
- When the user's instruction conflicts with an earlier one, ask which wins. Do not silently pick.

## Signs the context is degrading
- You repeat earlier mistakes, forget a constraint, or contradict a previous decision.
- The conversation has covered more than one unrelated task.
- Action: stop, write the session log and handoff in `NOTES.md`, and recommend a new session.

## Handoff file: `docs/sessions/NOTES.md`
Keep it under ~60 lines. Overwrite stale items; do not append forever.
Sections: Current goal, Decisions (with why), Open questions, Next step, Known issues.
