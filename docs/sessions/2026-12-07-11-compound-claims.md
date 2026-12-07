# Session 2026-12-07-11: Compound claims

## Goal
Give the valid refund window and incorrect shipping promise in one answer sentence separate verdicts, and publish the change on the existing feature branch.

## Plan
- Added a regression test before changing the splitter.
- Verified the original CLI command, the compound answer, and the full suite.
- Prepared the change and session records for the existing GitHub feature branch.

## Decisions

| Decision | Why | Rejected alternative |
| --- | --- | --- |
| Split answer clauses at `and` or `but` when each has its own subject and a recognized verb | Covered the compound answer while preserving common lists and conditions | Splitting every conjunction |
| Kept reference evidence at sentence level | Preserved the evidence strings and judge interface | Splitting the policy text into clauses |

## Work done
- The initial regression run reported `3 failed, 7 passed, 1 xfailed`. All three new compound variants were returned as one claim.
- Added the splitter and updated the README with its limits and an example.
- The prescribed CLI run reported two supported claims. The compound CLI run reported one supported and one contradicted claim with separate evidence.
- `python -m pytest -q` with cached pytest reported `11 passed, 1 xfailed`.
- Updated the rolling handoff and included the previous publication record.

## Mistakes / surprises
- An initial split treated a relative clause in a noun list as a separate claim. A regression check caught it, and the scope check was extended.

## Stopped at
The compound-claim change and CLI behavior were verified locally for publication.

## Next step
No remaining compound-claim implementation for the requested case.
