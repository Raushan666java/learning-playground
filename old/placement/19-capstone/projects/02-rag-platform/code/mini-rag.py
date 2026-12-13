"""
Mini RAG platform (stdlib only): chunking, TF-IDF with the hashing trick,
cosine retrieval, top-k search, and a deterministic mock LLM.

Run:   python mini-rag.py [--question "..." ] [--top-k 3]
Test:  python -m unittest discover -s tests -v

No third-party imports: hashlib supplies the hashing trick, math supplies
log/sqrt, and everything else is built from lists and dicts.
"""

import argparse
import hashlib
import math
import re

_TOKEN_RE = re.compile(r"[a-z0-9]+")


# ---------------------------------------------------------------- chunking


def chunk_text(text, chunk_size=50, overlap=5):
    """Split text into word windows of chunk_size words with overlap overlap."""
    if chunk_size < 1:
        raise ValueError("chunk_size must be >= 1")
    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be in [0, chunk_size)")
    words = text.split()
    if not words:
        return []
    if len(words) <= chunk_size:
        return [" ".join(words)]
    chunks = []
    start = 0
    while start < len(words):
        end = min(start + chunk_size, len(words))
        chunks.append(" ".join(words[start:end]))
        if end == len(words):
            break
        start += chunk_size - overlap
    return chunks


def tokenize(text, n_gram=None):
    """Lowercase word tokens, or character n-grams when n_gram is set."""
    if n_gram is None:
        return _TOKEN_RE.findall(text.lower())
    if n_gram < 1:
        raise ValueError("n_gram must be >= 1")
    cleaned = "".join(
        ch if ch.isalnum() or ch.isspace() else " " for ch in text.lower()
    )
    if len(cleaned) < n_gram:
        return [cleaned]
    return [cleaned[i:i + n_gram] for i in range(len(cleaned) - n_gram + 1)]


# ---------------------------------------------------------------- embedding


class HashVectorizer:
    """Sparse TF-IDF via the signed hashing trick: fixed memory, no vocabulary."""

    def __init__(self, dim=256, n_gram=None):
        self.dim = dim
        self.n_gram = n_gram
        self._idf = [0.0] * dim
        self.fitted = False

    def _slot(self, token):
        digest = hashlib.md5(token.encode("utf-8")).hexdigest()
        index = int(digest[0:4], 16) % self.dim
        sign = 1 if int(digest[4], 16) % 2 == 0 else -1
        return index, sign

    def fit(self, chunks):
        """Compute idf per slot: idf(t) = log((N+1)/(df(t)+1)) + 1."""
        n = len(chunks)
        doc_freq = [0] * self.dim
        for chunk in chunks:
            slots = set(self._slot(t)[0] for t in tokenize(chunk, self.n_gram))
            for idx in slots:
                doc_freq[idx] += 1
        self._idf = [math.log((n + 1) / (df + 1)) + 1 for df in doc_freq]
        self.fitted = True
        return self

    def transform(self, text):
        """Vectorize text: tf = 1 + log(count), signed into fixed slots."""
        counts = {}
        for token in tokenize(text, self.n_gram):
            counts[token] = counts.get(token, 0) + 1
        vector = [0.0] * self.dim
        for token, count in counts.items():
            idx, sign = self._slot(token)
            tf = 1.0 + math.log(count)
            vector[idx] += sign * tf * self._idf[idx]
        return vector


def cosine_similarity(a, b):
    """Cosine similarity between two vectors; 0.0 for zero vectors."""
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(x * x for x in b))
    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0
    return dot / (norm_a * norm_b)


# ---------------------------------------------------------------- retrieval


class MiniRAG:
    """Index documents, retrieve top-k chunks, and generate a mock-LLM answer."""

    def __init__(self, top_k=2, chunk_size=50, overlap=5, dim=256, n_gram=None):
        self.top_k = top_k
        self.chunk_size = chunk_size
        self.overlap = overlap
        self.vectorizer = HashVectorizer(dim, n_gram)
        self.chunks = []

    def index(self, documents):
        """Index (title, text) pairs into chunks; returns chunk count."""
        for title, text in documents:
            for piece in chunk_text(text, self.chunk_size, self.overlap):
                self.chunks.append({"title": title, "text": piece})
        self.vectorizer.fit([c["text"] for c in self.chunks])
        self._vectors = [self.vectorizer.transform(c["text"]) for c in self.chunks]
        return len(self.chunks)

    def retrieve(self, query, top_k=None):
        """Top-k chunks by cosine similarity, scores sorted descending."""
        top_k = self.top_k if top_k is None else top_k
        qvec = self.vectorizer.transform(query)
        scored = [
            (cosine_similarity(qvec, vec), i) for i, vec in enumerate(self._vectors)
        ]
        scored.sort(key=lambda pair: pair[0], reverse=True)
        return [(round(score, 4), self.chunks[i]) for score, i in scored[:top_k]]

    def answer(self, query, top_k=None):
        """Full RAG answer: retrieve then generate with the mock LLM."""
        results = self.retrieve(query, top_k)
        return MockLLM().generate(query, results)


class MockLLM:
    """Deterministic template-based generator that always quotes the passages."""

    def generate(self, question, results):
        scores = ", ".join("%.4f" % score for score, _ in results)
        top_text = results[0][1]["text"] if results else "(no passages retrieved)"
        return (
            "Question: %s\n"
            "Retrieved %d passages (scores [%s]).\n"
            "Summary: the top-ranked passage states: %s"
        ) % (question, len(results), scores, top_text)


# ---------------------------------------------------------------- sample data


SAMPLE_DOCS = [
    ("gradient-descent",
     "Gradient descent is an optimization algorithm used to minimize a loss "
     "function. The loss function measures how wrong the model predictions are "
     "compared to the actual targets. Gradient descent iteratively updates the "
     "model weights in the direction that reduces the loss. At each step the "
     "algorithm computes the gradient of the loss with respect to the weights "
     "and moves the weights a small distance opposite to the gradient. The step "
     "size is controlled by the learning rate. A high learning rate can "
     "overshoot the minimum while a low learning rate converges slowly. "
     "Gradient descent repeats this update loop until the loss stops decreasing "
     "or a maximum number of epochs is reached. Because the loss function is "
     "usually smooth, following the negative gradient reliably leads to a local "
     "minimum. This is why gradient descent is the workhorse behind training "
     "neural networks and linear models."),
    ("linear-regression",
     "Linear regression models the relationship between input features and a "
     "numeric target with a straight line. The model predicts the target as a "
     "weighted sum of the features plus an intercept. Training a linear "
     "regression model means finding the weights that minimize the mean squared "
     "error between predictions and actual targets. Two common approaches are "
     "the normal equation and gradient descent. The normal equation computes "
     "the optimal weights directly using matrix operations while gradient "
     "descent approaches the optimum iteratively. Because linear regression is "
     "simple, fast, and interpretable, it is often the first model applied to a "
     "new dataset. Its coefficients tell you how much each feature contributes "
     "to the target. Feature scaling helps gradient descent converge faster "
     "because all features then vary on a similar scale."),
    ("rest-api",
     "A REST API exposes resources over HTTP using standard methods. GET "
     "retrieves a resource, POST creates a new resource, PUT replaces a "
     "resource, PATCH updates part of a resource, and DELETE removes a "
     "resource. Clients and servers exchange JSON payloads with well known "
     "status codes such as 200 for success, 400 for a bad request, 404 for a "
     "missing resource, and 500 for a server error. REST APIs are stateless "
     "which means each request carries all the information the server needs. "
     "URLs identify resources and HTTP methods define the action to perform. "
     "This uniform interface makes REST APIs simple to consume from any "
     "programming language. Good API design includes clear error messages, "
     "input validation, pagination for large collections, and versioning so "
     "breaking changes do not break existing clients."),
    ("vector-database",
     "A vector database stores embeddings and answers similarity questions. "
     "Documents are split into chunks and each chunk is converted into a "
     "numeric vector that captures its meaning. When a user asks a question the "
     "same embedder converts the question into a vector and the database finds "
     "the chunks whose vectors are closest using a similarity metric such as "
     "cosine similarity. Retrieval augmented generation combines this "
     "retrieval step with a language model. The model receives the retrieved "
     "chunks together with the question and writes an answer grounded in those "
     "passages. This reduces hallucinations because the model must cite real "
     "content. Vector databases use approximate nearest neighbor indexes to "
     "search millions of vectors in milliseconds. Chunking strategy, embedding "
     "quality, and retrieval score thresholds all affect answer quality."),
]

DEFAULT_QUESTION = "How does gradient descent minimize the loss function?"


# ---------------------------------------------------------------- CLI


def main():
    parser = argparse.ArgumentParser(description="Mini RAG engine (stdlib only)")
    parser.add_argument("--question", default=DEFAULT_QUESTION, help="query to answer")
    parser.add_argument("--top-k", type=int, default=3, help="chunks to retrieve")
    parser.add_argument("--dim", type=int, default=256, help="vector dimension")
    parser.add_argument("--chunk-size", type=int, default=50, help="words per chunk")
    parser.add_argument("--overlap", type=int, default=5, help="chunk overlap words")
    args = parser.parse_args()

    rag = MiniRAG(top_k=args.top_k, chunk_size=args.chunk_size,
                  overlap=args.overlap, dim=args.dim)
    count = rag.index(SAMPLE_DOCS)
    print("Indexed %d documents -> %d chunks (vector dim=%d)"
          % (len(SAMPLE_DOCS), count, args.dim))
    print("Question: %s" % args.question)
    print("Top %d retrieved chunks:" % args.top_k)
    for rank, (score, chunk) in enumerate(rag.retrieve(args.question), 1):
        snippet = chunk["text"][:90]
        print("  #%d score=%.4f [%s] %s" % (rank, score, chunk["title"], snippet))
    print("Generated answer (mock LLM):")
    print(rag.answer(args.question))


if __name__ == "__main__":
    main()
