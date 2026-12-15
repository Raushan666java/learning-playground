"""
Unit tests for the mini RAG engine (stdlib unittest).

Run from the project root:
    python -m unittest discover -s tests -v

The code module lives in code/mini-rag.py (hyphen in the filename), so it is
loaded via importlib like every capstone module in this repo.
"""

import importlib.util
import os
import unittest

_CODE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code")
_MODULE_PATH = os.path.join(_CODE_DIR, "mini-rag.py")

spec = importlib.util.spec_from_file_location("mini_rag", _MODULE_PATH)
rag = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rag)


class TestChunking(unittest.TestCase):
    def test_short_text_is_single_chunk(self):
        chunks = rag.chunk_text("alpha beta gamma", chunk_size=10, overlap=2)
        self.assertEqual(chunks, ["alpha beta gamma"])

    def test_chunk_sizes_never_exceed_chunk_size(self):
        text = " ".join("w%d" % i for i in range(25))
        chunks = rag.chunk_text(text, chunk_size=10, overlap=3)
        for chunk in chunks:
            self.assertLessEqual(len(chunk.split()), 10)
        self.assertEqual(len(chunks), 4)

    def test_overlap_boundaries(self):
        words = ["w%d" % i for i in range(25)]
        text = " ".join(words)
        chunks = rag.chunk_text(text, chunk_size=10, overlap=3)
        self.assertEqual(chunks[0].split(), words[0:10])
        self.assertEqual(chunks[1].split(), words[7:17])
        self.assertEqual(chunks[2].split(), words[14:24])
        self.assertEqual(chunks[3].split(), words[21:25])

    def test_empty_text_yields_no_chunks(self):
        self.assertEqual(rag.chunk_text("", chunk_size=10, overlap=2), [])

    def test_invalid_overlap_raises(self):
        with self.assertRaises(ValueError):
            rag.chunk_text("a b c d e f g h", chunk_size=10, overlap=10)
        with self.assertRaises(ValueError):
            rag.chunk_text("a b c d e f g h", chunk_size=0, overlap=0)


class TestIndexing(unittest.TestCase):
    def test_index_builds_chunks_and_vectors(self):
        engine = rag.MiniRAG(top_k=2)
        count = engine.index(rag.SAMPLE_DOCS)
        self.assertGreater(count, 0)
        self.assertEqual(count, len(engine.chunks))
        self.assertTrue(engine.vectorizer.fitted)
        for vector in engine._vectors:
            self.assertEqual(len(vector), engine.vectorizer.dim)

    def test_index_is_deterministic(self):
        a = rag.MiniRAG(top_k=2)
        b = rag.MiniRAG(top_k=2)
        a.index(rag.SAMPLE_DOCS)
        b.index(rag.SAMPLE_DOCS)
        self.assertEqual(a._vectors, b._vectors)
        self.assertEqual([c["text"] for c in a.chunks],
                         [c["text"] for c in b.chunks])

    def test_each_chunk_keeps_its_title(self):
        engine = rag.MiniRAG(top_k=1)
        engine.index(rag.SAMPLE_DOCS)
        titles = {c["title"] for c in engine.chunks}
        self.assertTrue({"gradient-descent", "rest-api"} <= titles)

    def test_chunk_count_grows_with_document_size(self):
        short_doc = [("doc", "hello world")]
        long_doc = [("doc", "word " * 500)]
        engine_short = rag.MiniRAG(top_k=1, chunk_size=50, overlap=5)
        engine_long = rag.MiniRAG(top_k=1, chunk_size=50, overlap=5)
        short_count = engine_short.index(short_doc)
        long_count = engine_long.index(long_doc)
        self.assertLess(short_count, long_count)


class TestRetrieval(unittest.TestCase):
    def setUp(self):
        self.engine = rag.MiniRAG(top_k=3, chunk_size=50, overlap=5)
        self.engine.index(rag.SAMPLE_DOCS)

    def test_top_result_is_relevant_document(self):
        results = self.engine.retrieve(
            "How does gradient descent minimize the loss function?", top_k=1)
        self.assertEqual(results[0][1]["title"], "gradient-descent")

    def test_rest_api_query_finds_rest_doc(self):
        results = self.engine.retrieve(
            "What does a REST API use HTTP methods for?", top_k=1)
        self.assertEqual(results[0][1]["title"], "rest-api")

    def test_top_k_respected(self):
        results = self.engine.retrieve("vector database", top_k=2)
        self.assertEqual(len(results), 2)

    def test_top_k_ordering_descending(self):
        results = self.engine.retrieve("gradient descent", top_k=3)
        scores = [score for score, _ in results]
        self.assertEqual(scores, sorted(scores, reverse=True))
        self.assertGreaterEqual(scores[0], scores[-1])

    def test_char_ngram_mode_still_retrieves(self):
        engine = rag.MiniRAG(top_k=3, dim=512, n_gram=3)
        engine.index(rag.SAMPLE_DOCS)
        results = engine.retrieve("vector database similarity", top_k=3)
        titles = [c["title"] for _, c in results]
        self.assertIn("vector-database", titles)


class TestAnswerGeneration(unittest.TestCase):
    def test_answer_contains_retrieved_content(self):
        engine = rag.MiniRAG(top_k=2)
        engine.index(rag.SAMPLE_DOCS)
        question = "How does gradient descent minimize the loss function?"
        answer = engine.answer(question)
        top_text = engine.retrieve(question, top_k=1)[0][1]["text"]
        self.assertIn("Question: " + question, answer)
        self.assertIn("Retrieved 2 passages", answer)
        self.assertIn(top_text[:60], answer)

    def test_answer_is_deterministic(self):
        engine = rag.MiniRAG(top_k=2)
        engine.index(rag.SAMPLE_DOCS)
        question = "What is a vector database used for?"
        self.assertEqual(engine.answer(question), engine.answer(question))

    def test_cosine_similarity_bounds(self):
        a = [1.0, 0.0, 0.0]
        b = [0.0, 1.0, 0.0]
        self.assertAlmostEqual(rag.cosine_similarity(a, b), 0.0, places=9)
        self.assertAlmostEqual(rag.cosine_similarity(a, a), 1.0, places=9)
        self.assertEqual(rag.cosine_similarity([0.0, 0.0], [1.0, 1.0]), 0.0)


if __name__ == "__main__":
    unittest.main()
