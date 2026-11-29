import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from topics import tokenize, top_terms, vague_ratio  # noqa: E402


def test_tokenize_lowercases_and_drops_stopwords():
    assert tokenize("The Battery is GREAT, really great!", ["the", "is"]) == ["battery", "great", "really", "great"]


def test_tokenize_handles_none():
    assert tokenize(None) == []


def test_vague_ratio():
    assert vague_ratio(["maybe", "good", "battery", "some"], ["maybe", "some"]) == 0.5
    assert vague_ratio([], ["maybe"]) == 0.0


def test_top_terms():
    assert top_terms([["a1x", "b2y"], ["a1x"]], 1) == [("a1x", 2)]
