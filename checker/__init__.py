"""Check an answer against a reference with deterministic rules."""

import re
from collections.abc import Callable, Sequence
from typing import Literal, TypedDict


Verdict = Literal["supported", "partial", "unsupported", "contradicted"]


class ClaimResult(TypedDict):
    claim: str
    verdict: Verdict
    evidence: str | None
    score: float


Judge = Callable[[str, Sequence[str]], ClaimResult]

_SENTENCE_BREAK = re.compile(r"(?<=[.!?])\s+")
_TOKEN = re.compile(r"\d+(?:\.\d+)?|[^\W\d_]+")
_STOPWORDS = frozenset(
    "a an and are be been by can could did do does for from had has have he her "
    "his i if in is it its of on or our she should that the their them they this "
    "those to was we were will with would you your".split()
)
_NEGATIONS = frozenset({"no", "not", "never", "non", "without"})
_HIGH_OVERLAP = 0.80
_LOW_OVERLAP = 0.40


def _split_sentences(text: str) -> list[str]:
    return [sentence for sentence in _SENTENCE_BREAK.split(text.strip()) if sentence]


def _stem(word: str) -> str:
    if len(word) > 4 and word.endswith("ies"):
        return word[:-3] + "y"
    if len(word) > 5 and word.endswith("ing"):
        return word[:-3]
    if len(word) > 4 and word.endswith("ed"):
        return word[:-2]
    if len(word) > 3 and word.endswith("s") and not word.endswith(("ss", "us", "is")):
        return word[:-1]
    return word


def _normalize(text: str) -> tuple[str, ...]:
    text = text.casefold().replace("’", "'")
    text = re.sub(r"\b(?:cannot|can't)\b", "can not", text)
    text = re.sub(r"\bwon't\b", "will not", text)
    text = re.sub(r"n't\b", " not", text)
    text = re.sub(r"\bnonrefundable\b", "non refundable", text)
    text = re.sub(r"\bunused\b", "not used", text)
    return tuple(_stem(word) for word in _TOKEN.findall(text) if word not in _STOPWORDS)


def _quantities(words: tuple[str, ...]) -> dict[tuple[str, ...], set[str]]:
    """Group numbers by the unit immediately following them, if present."""
    quantities: dict[tuple[str, ...], set[str]] = {}
    for index, word in enumerate(words):
        if word[0].isdigit():
            unit = words[index + 1 : index + 2]
            if unit in {("business",), ("calendar",), ("working",)}:
                unit = words[index + 1 : index + 3]
            quantities.setdefault(unit, set()).add(word)
    return quantities


def _number_mismatch(
    claim: tuple[str, ...], evidence: tuple[str, ...], shared_topic: set[str]
) -> bool:
    evidence_quantities = _quantities(evidence)
    for unit, amounts in _quantities(claim).items():
        other_amounts = evidence_quantities.get(unit)
        if other_amounts and amounts.isdisjoint(other_amounts) and shared_topic.difference(unit):
            return True
    return False


def judge(claim: str, evidence_sentences: Sequence[str]) -> ClaimResult:
    """Select the highest-overlap evidence and apply the default verdict rules."""
    claim_tokens = _normalize(claim)
    claim_words = set(claim_tokens) - _NEGATIONS
    best_evidence = None
    best_tokens: tuple[str, ...] = ()
    best_score = 0.0

    for sentence in evidence_sentences:
        tokens = _normalize(sentence)
        score = len(claim_words.intersection(tokens)) / max(1, len(claim_words))
        if best_evidence is None or score > best_score:
            best_evidence = sentence
            best_tokens = tokens
            best_score = score

    claim_topic = {word for word in claim_words if not word[0].isdigit()}
    shared_topic = claim_topic.intersection(best_tokens)
    same_rule = len(shared_topic) / max(1, len(claim_topic)) >= _HIGH_OVERLAP
    negation_mismatch = _NEGATIONS.isdisjoint(claim_tokens) != _NEGATIONS.isdisjoint(best_tokens)

    verdict: Verdict
    if same_rule and (_number_mismatch(claim_tokens, best_tokens, shared_topic) or negation_mismatch):
        verdict = "contradicted"
    elif best_score >= _HIGH_OVERLAP:
        verdict = "supported"
    elif best_score >= _LOW_OVERLAP:
        verdict = "partial"
    else:
        verdict = "unsupported"

    return {"claim": claim, "verdict": verdict, "evidence": best_evidence, "score": best_score}


def check_groundedness(
    reference: str, answer: str, *, judge_claim: Judge = judge
) -> list[ClaimResult]:
    """Return one result per answer sentence, in order."""
    evidence_sentences = _split_sentences(reference)
    return [judge_claim(claim, evidence_sentences) for claim in _split_sentences(answer)]
