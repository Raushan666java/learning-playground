import numpy as np

from app.embeddings import HashingEmbedder, get_embedder, tokenize


def test_tokenize_lowercases_and_strips_punctuation():
    assert tokenize("Refund POLICY, 14 days!") == ["refund", "policy", "14", "days"]


def test_embeddings_are_deterministic():
    embedder = HashingEmbedder(dim=256)
    a = embedder.embed(["refund window is fourteen days"])
    b = embedder.embed(["refund window is fourteen days"])
    assert np.allclose(a, b)


def test_embeddings_are_l2_normalised():
    vectors = HashingEmbedder(dim=128).embed(["hello world", "another document here"])
    norms = np.linalg.norm(vectors, axis=1)
    assert np.allclose(norms, 1.0, atol=1e-5)


def test_similar_text_scores_higher_than_unrelated_text():
    embedder = HashingEmbedder(dim=512)
    query = embedder.embed(["refund within fourteen days"])[0]
    close = embedder.embed(["you may request a refund within fourteen days of charge"])[0]
    far = embedder.embed(["scim provisioning synchronises group membership"])[0]
    assert float(query @ close) > float(query @ far)


def test_unknown_provider_raises():
    import pytest

    with pytest.raises(ValueError):
        get_embedder("does-not-exist")


def test_openai_provider_requires_key():
    import pytest

    with pytest.raises(ValueError):
        get_embedder("openai", api_key=None)


def test_stem_folds_plurals():
    from app.embeddings import stem

    assert stem("refunds") == stem("refund")
    assert stem("days") == stem("day")
    assert stem("requests") == stem("request")
    assert stem("policies") == "policy"
    assert stem("processes") == "process"


def test_stem_folds_verb_endings():
    from app.embeddings import stem

    assert stem("issued") == stem("issue")
    assert stem("charged") == stem("charge")
    assert stem("retained") == stem("retain")
    assert stem("shipped") == "ship"


def test_stem_leaves_short_and_numeric_tokens_alone():
    from app.embeddings import stem

    assert stem("day") == "day"
    assert stem("is") == "is"
    assert stem("404") == "404"


def test_content_tokens_folds_case_and_inflection():
    from app.embeddings import content_tokens

    assert content_tokens("Refunds and Rate Limits") == content_tokens("refund rate limit")
