# Task brief: groundedness checker

Read this fully, then follow `AGENTS.md`. **Do not write code yet.**
First reply with a short plan (see "What to do first") and wait for approval.

## Problem
A support team's AI assistant answers customers from a policy document.
Sometimes it adds things the policy never says. Build a small checker:
given a reference document and an AI answer, say which parts of the answer
the document supports and which it does not.

## Core deliverables (required)
1. A function and CLI taking a reference text and an answer, returning a verdict per claim.
2. Three example cases, written by us: one supported, one unsupported, one in between.
3. One or two tests that run those cases.
4. One-command run, plus a README.

## Stretch (optional, skipping costs nothing)
- Flag required facts from the reference that the answer left out.
- More cases: contradicts the reference, off topic.
- A short note on where the checker gets it wrong. **Do this one regardless.**

## Constraints
- No paid API and no network calls. Deterministic checks only.
- Standard library only if possible. Ask before adding any dependency.
- Any secrets, `.env`, or proprietary code stays out of the repo (public repo).
- Time budget: about one hour. If stuck, stop and report where.

## Verdicts
| Verdict | Meaning |
|---|---|
| supported | Reference says this, possibly reworded |
| partial | Part of the claim is backed, part is not (right window, wrong condition) |
| unsupported | Reference says nothing about it |
| contradicted | Reference says the opposite: different number, or negation flipped |

## Chosen design (push back if you disagree, with reasons)
1. **Split the answer into claims.** Sentence level first. Splitting on "and" or "," only when both sides are long enough to be separate facts is a possible later improvement.
2. **Normalise.** Lowercase, strip punctuation and stopwords, light stemming (refunded ~ refund).
3. **Find best evidence.** For each claim, score every reference sentence by the share of the claim's content words it contains. Keep the best one.
4. **Judge, in this order:**
   1. Claim has a number the evidence lacks, and evidence has a different number for the same thing: **contradicted**.
   2. Negation mismatch between claim and evidence: **contradicted**.
   3. Overlap >= high threshold: **supported**.
   4. Overlap between thresholds: **partial**.
   5. Overlap < low threshold: **unsupported**.
5. **Output** a list of `{claim, verdict, evidence, score}` plus a one-line summary.

Why not TF-IDF or embeddings: more code or dependencies for a small gain on a
policy document of about ten sentences, and they still confuse "14 days" with "30 days".

## Design requirement: swappable judge
Keep the verdict step behind a small interface (one function, e.g.
`judge(claim, evidence_sentences) -> Verdict`). The rule-based judge is the default.
The README should say an NLI model or LLM judge could plug into the same interface,
and which failure cases that would and would not fix. Do **not** implement it unless asked.

## Example cases to write first (tests before code)
Use a reference like:
> Refunds are available within 30 days of purchase. Items must be unused.
> Shipping fees are non-refundable. Refunds are issued to the original payment method within 5 business days.

| Case | Answer idea | Expected |
|---|---|---|
| supported | "You can get a refund within 30 days if the item is unused." | all claims supported |
| unsupported | "Returns are free and we offer store credit bonuses." | all claims unsupported |
| in between | "Refunds are available within 30 days, and you also get your shipping fee back." | first claim supported, second contradicted or partial |

Optional extras: contradicts ("14 days"), off topic ("Our office is in Delhi").
Add **one case the checker is known to get wrong** (e.g. paraphrase with no shared
words: "money back within a month"), marked as an expected failure with a comment explaining why.

## Acceptance criteria
- [ ] `python -m pytest -q` passes (known-failure case marked `xfail`, not deleted).
- [ ] `python -m checker --reference <file> --answer <file>` prints verdicts.
- [ ] README has: what it does, the one-command run, the approach, where it gets things wrong, and **one thing I would change**.
- [ ] Session log written in `docs/sessions/`, `NOTES.md` updated.
- [ ] No secrets, no stray files, commits follow `.agents/rules/git.md`.

## What to do first
Reply with:
1. A plan of 5-8 steps with the files you will create.
2. Any disagreement with the chosen design, and why.
3. Any assumption you are making that I should confirm.

Then wait. I will push back before you write code.
