from pathlib import Path

import pytest

from checker import check_groundedness


EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


@pytest.mark.parametrize(
    ("case", "expected_verdicts", "evidence_lines"),
    [
        ("case1", ["supported", "supported"], (0, 1)),
        ("case2", ["unsupported", "unsupported"], (None, None)),
        ("case3", ["supported", "contradicted"], (0, 2)),
    ],
    ids=["supported", "unsupported", "mixed"],
)
def test_example(case, expected_verdicts, evidence_lines):
    reference = (EXAMPLES / f"{case}_ref.txt").read_text(encoding="utf-8")
    answer = (EXAMPLES / f"{case}_ans.txt").read_text(encoding="utf-8")

    results = check_groundedness(reference, answer)

    assert [result["claim"] for result in results] == answer.splitlines()
    assert [result["verdict"] for result in results] == expected_verdicts
    for result, evidence_line in zip(results, evidence_lines):
        assert 0 <= result["score"] <= 1
        if evidence_line is not None:
            assert result["evidence"] == reference.splitlines()[evidence_line]


@pytest.mark.parametrize("conjunction", [", and", " and", ", but"])
def test_compound_claims_get_separate_verdicts(conjunction):
    reference = (EXAMPLES / "case1_ref.txt").read_text(encoding="utf-8")
    refund_claim = "Refunds are available within 30 days of purchase"
    shipping_claim = "shipping fees are refundable."
    answer = f"{refund_claim}{conjunction} {shipping_claim}"

    results = check_groundedness(reference, answer)

    assert [result["claim"] for result in results] == [refund_claim, shipping_claim]
    assert [result["verdict"] for result in results] == ["supported", "contradicted"]
    assert [result["evidence"] for result in results] == [
        reference.splitlines()[0],
        reference.splitlines()[2],
    ]


@pytest.mark.parametrize(
    "answer",
    [
        "Refunds are available for shirts and shoes.",
        "Refunds are available and are issued to the original payment method.",
        "Refunds are available if items are unused and the original receipt is included.",
        "Refunds are available to buyers and sellers when they have a receipt.",
        "Refunds are available to buyers and sellers who are under 18.",
    ],
)
def test_dependent_phrases_stay_in_their_claim(answer):
    results = check_groundedness("", answer)

    assert [result["claim"] for result in results] == [answer]


# The wording shares too few content words with the refund-window sentence.
@pytest.mark.xfail(
    reason="Word overlap misses the refund-window paraphrase",
    raises=AssertionError,
    strict=True,
)
def test_refund_window_paraphrase():
    reference = (EXAMPLES / "case1_ref.txt").read_text(encoding="utf-8")
    answer = "You have thirty days after buying to get your money back."

    results = check_groundedness(reference, answer)

    assert [result["verdict"] for result in results] == ["supported"]
