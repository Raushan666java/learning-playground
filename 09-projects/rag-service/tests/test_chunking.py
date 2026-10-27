from app.chunking import chunk_document, chunk_text, split_sentences


def test_split_sentences_handles_common_punctuation():
    text = "First sentence. Second one! Third question? Fourth."
    assert split_sentences(text) == [
        "First sentence.",
        "Second one!",
        "Third question?",
        "Fourth.",
    ]


def test_chunk_text_produces_multiple_chunks_for_long_text():
    text = " ".join(f"Sentence number {i} talks about topic {i}." for i in range(80))
    chunks = chunk_text(text, size=300, overlap=60)
    assert len(chunks) > 1
    assert all(chunk.strip() for chunk in chunks)


def test_chunk_text_overlaps_adjacent_chunks():
    text = " ".join(f"Token{i} appears here in a fairly long sentence." for i in range(60))
    chunks = chunk_text(text, size=250, overlap=100)
    # Some sentence from chunk N must reappear at the start of chunk N+1.
    first_tail = set(chunks[0].split()[-6:])
    second_head = set(chunks[1].split()[:20])
    assert first_tail & second_head


def test_chunk_text_rejects_invalid_overlap():
    import pytest

    with pytest.raises(ValueError):
        chunk_text("some text", size=100, overlap=100)


def test_chunk_document_assigns_stable_ids_and_offsets():
    text = "Alpha beta gamma. Delta epsilon zeta. Eta theta iota."
    chunks = chunk_document("doc-a", text, size=40, overlap=10)
    assert chunks
    assert all(c.doc_id == "doc-a" for c in chunks)
    assert chunks[0].chunk_id == "doc-a::p1::0"
    assert all(c.end > c.start for c in chunks)


def test_empty_input_returns_no_chunks():
    assert chunk_text("") == []
    assert chunk_document("doc", "   ") == []


def test_markdown_headings_are_converted_to_sentences():
    from app.chunking import strip_markdown

    cleaned = strip_markdown("## Refund window\nNew subscriptions are eligible.")
    assert "##" not in cleaned
    assert cleaned.startswith("Refund window:")
    assert "New subscriptions are eligible." in cleaned


def test_heading_merges_with_its_section_instead_of_standing_alone():
    from app.chunking import split_sentences, strip_markdown

    cleaned = strip_markdown("## Refund window\nNew subscriptions are eligible.")
    sentences = split_sentences(cleaned)
    # A standalone heading sentence would outrank the real answer during
    # extraction; the colon keeps heading and body in one unit.
    assert sentences == ["Refund window: New subscriptions are eligible."]


def test_markdown_bullets_and_emphasis_are_removed():
    from app.chunking import strip_markdown

    cleaned = strip_markdown("- **Bold** item\n- `code` item")
    assert "**" not in cleaned
    assert "`" not in cleaned
    assert cleaned.startswith("Bold item")
