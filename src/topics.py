"""Small, testable topic-modelling helpers used by the notebook."""
from __future__ import annotations

import re
from collections import Counter
from typing import Iterable

TOKEN_RE = re.compile(r"[a-zA-Z][a-zA-Z'-]+")


def tokenize(text: str, stopwords: Iterable[str] = ()) -> list[str]:
    stop = {w.lower() for w in stopwords}
    return [t for t in (m.group(0).lower() for m in TOKEN_RE.finditer(text or "")) if len(t) > 2 and t not in stop]


def vague_ratio(tokens: list[str], vague_words: Iterable[str]) -> float:
    """Share of tokens that are vague words (0.0 when empty)."""
    if not tokens:
        return 0.0
    vague = {w.lower() for w in vague_words}
    return sum(t in vague for t in tokens) / len(tokens)


def top_terms(docs: list[list[str]], n: int = 10) -> list[tuple[str, int]]:
    return Counter(t for d in docs for t in d).most_common(n)


def lda_topics(docs: list[list[str]], num_topics: int = 5, passes: int = 10, seed: int = 42):
    """Train a gensim LDA model and return (model, coherence)."""
    from gensim.corpora import Dictionary
    from gensim.models import CoherenceModel, LdaModel

    dictionary = Dictionary(docs)
    corpus = [dictionary.doc2bow(d) for d in docs]
    model = LdaModel(corpus, id2word=dictionary, num_topics=num_topics, passes=passes, random_state=seed)
    coherence = CoherenceModel(model=model, texts=docs, dictionary=dictionary, coherence="c_v").get_coherence()
    return model, coherence
