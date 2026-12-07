# Groundedness checker

Check an AI answer against a policy document. The checker gives each answer sentence a verdict, shows the closest reference sentence and its overlap score, and prints verdict totals. It runs locally with Python 3.10 or later and uses only the standard library.

## Run

From the repository root, pass two UTF-8 text files.

```sh
python -m checker --reference examples/case1_ref.txt --answer examples/case1_ans.txt
```

| Example | Expected verdicts in answer order |
| --- | --- |
| `case1` | Supported, supported |
| `case2` | Unsupported, unsupported |
| `case3` | Supported, contradicted |

The Python API is `checker.check_groundedness(reference, answer)`. It accepts the text strings and returns one dictionary per claim with `claim`, `verdict`, `evidence`, and `score`.

## Approach

1. Split both texts at sentence boundaries. Lowercase the words, remove punctuation and common stopwords, and reduce some word endings so that `refunds` and `refunded` match `refund`.
2. For each claim, score each reference sentence by the fraction of the claim's distinct content words it contains. Keep the highest-scoring sentence. The first sentence wins ties.
3. Check for a contradiction when the evidence matches at least 80% of the claim's nonnumeric content words. A flipped negation or different numbers in matching unit groups can trigger `contradicted`.
4. Apply the overlap thresholds to the remaining claims. A score of 80% or more is `supported`, 40% to below 80% is `partial`, and below 40% is `unsupported`.

A contradicted claim can have a high overlap score. For example, “Shipping fees are refundable” shares its content words with “Shipping fees are non-refundable.”

## Where it gets things wrong

- A low-overlap paraphrase can be missed. For example, “You have thirty days after buying to get your money back” expresses the same refund window with mostly different words. The test suite records this as an expected failure.
- The default judge uses one evidence sentence per claim. It can miss support that spans multiple sentences, and the first sentence can win a tie even when another is more relevant.
- Word overlap can miss who did what. The number and negation rules can also misread which part of a compound sentence a quantity or negation applies to. The thresholds are heuristics for the small examples.

The default judge can be swapped with a callable passed as `judge_claim`. It accepts a claim and the reference sentences and returns the same result fields. An NLI model or LLM judge could recognize more paraphrases and handle some differences in word order and negation. Sentence splitting would still determine the claims, and the replacement judge would still need to locate the relevant evidence and check quantities accurately.

**One thing I would change.** Split compound sentences at conjunctions that join two complete statements. That would let the checker support a refund window and contradict a shipping fee promise when both appear in one sentence.

## Tests

With pytest available in your development environment, run the suite from the repository root.

```sh
python -m pytest -q
```
