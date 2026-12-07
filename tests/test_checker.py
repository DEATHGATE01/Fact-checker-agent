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
