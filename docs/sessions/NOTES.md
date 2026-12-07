# Rolling handoff (keep under ~60 lines, overwrite stale items)

## Current goal
The checker function, CLI, examples, tests, and README are complete locally.

## Decisions
- Deterministic checker: content-word overlap + number check + negation check, with a `partial` verdict.
- Verdict step sits behind a swappable `judge` interface; NLI/LLM judge is README-only, not built.
- Standard library only; tests written before code.
- Kept the example answers sentence-based and used the same refund policy for all three pairs.
- Expected verdicts in example order: supported / supported, unsupported / unsupported, supported / contradicted.
- Defined `check_groundedness(reference, answer)` as the public function and wrote the three example tests plus one strict expected failure.
- Implemented the checker and its swappable judge in `checker/__init__.py`.
- Added `checker/__main__.py` with a UTF-8 file-based CLI, per-claim output, and summary counts.
- Used 0.80 for supported and 0.40 for partial, with the first sentence winning overlap ties.
- Gated contradictions on high nonnumeric claim overlap and compared numbers in matching unit groups.
- Documented the approach, judge interface, failure cases, and compound claim splitting as the next improvement in `README.md`.
- Renamed `gitignore` to `.gitignore` so Git applies the existing rules.
- Initialized local Git on `feat/groundedness-checker` and set the supplied GitHub repository as `origin`.

## Open questions
- None for the core brief.

## Next step
No remaining implementation work for the core brief. All three CLI examples passed on rerun, and the earlier nine end-to-end checks passed. The checker and its tests are in local commit `c994520` on `feat/groundedness-checker`.

## Known issues
- Pytest is missing from the default Python import path. With cached pytest libraries on `PYTHONPATH`, plugin autoload disabled, and the cache provider disabled, `python -m pytest -q` reported `3 passed, 1 xfailed`.
- The thresholds are heuristic. The example cases do not establish accuracy on other policy documents.
