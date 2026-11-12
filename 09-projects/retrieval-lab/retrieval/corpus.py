"""A small corpus with deliberately awkward content.

Every document here exists to break a different naive assumption:

  * refund-policy   - prose, chunking is easy, retrieval should work
  * api-reference   - error codes and a parameter table. Dense retrieval fails here.
  * product-spec    - numbers and a capacity table that splits across chunks
  * escalation      - names and job titles. Keyword exact-match matters.

If your retrieval works on refund-policy and fails on api-reference, you have
learned the single most useful fact about RAG: dense retrieval is bad at exact
tokens, and most enterprise documents are full of exact tokens.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Page:
    number: int
    text: str


@dataclass(frozen=True)
class Document:
    doc_id: str
    title: str
    pages: tuple[Page, ...]


REFUND_POLICY = Document(
    doc_id="refund-policy",
    title="Refund and Cancellation Policy",
    pages=(
        Page(
            1,
            """Refund and Cancellation Policy

This policy covers orders placed through the self-service portal. It does not
apply to enterprise contracts, which follow the master services agreement.

A customer may cancel any order before it enters the shipped state. Cancellation
is immediate and the full amount is released back to the original payment method.

Once an order has shipped, cancellation is no longer available. The customer must
instead request a return within the return window described in section 3.""",
        ),
        Page(
            2,
            """3. Returns and refunds

A return may be requested within 14 calendar days of delivery. The item must be
unused and in its original packaging. Returns are inspected on arrival and the
refund is approved or declined within two business days of inspection.

Approved refunds are returned to the original payment method. Card refunds
typically settle in five to seven business days depending on the issuing bank.
UPI and net banking refunds usually settle within two business days.

Shipping charges are refunded only when the return is due to a defect or an
incorrect item being dispatched.""",
        ),
        Page(
            3,
            """5. Exceptions

Customised and made-to-order items are not eligible for return unless defective.
Digital licence keys are non-refundable once revealed.

If a refund is not received within ten business days of approval, the customer
should contact support with the order reference and the approval date. Support
will raise a trace with the payment processor.

Refunds above 25,000 INR require a manual review by the finance team before
release. This review adds one to three business days.""",
        ),
    ),
)

API_REFERENCE = Document(
    doc_id="api-reference",
    title="Payments API Reference",
    pages=(
        Page(
            1,
            """Payments API Reference

Base URL: https://api.example.com/v2

Authentication uses a bearer token in the Authorization header. Tokens expire
after 3600 seconds and must be refreshed using the /auth/refresh endpoint.

All requests must include a Content-Type of application/json. Requests without
it are rejected with status 415.""",
        ),
        Page(
            2,
            """Error codes

E4001  Malformed JSON body
E4003  Missing required field
E4010  Token expired
E4021  Currency not supported for this merchant account
E4032  Idempotency key reused with a different payload
E4290  Rate limit exceeded, retry after the value in the Retry-After header
E5001  Upstream processor timeout
E5004  Settlement account not configured

Codes in the E4xxx range are client errors and should not be retried without a
change to the request. Codes in the E5xxx range are transient and may be retried
with exponential backoff, starting at 500 milliseconds.""",
        ),
        Page(
            3,
            """Rate limits

Plan          Requests per minute     Burst
Starter       60                      120
Growth        600                     1200
Enterprise    6000                    12000

Burst allows short spikes above the per-minute rate. Once burst is exhausted the
API returns E4290 until the window refills.

Idempotency keys must be unique per logical operation and are retained for 24
hours. Reusing a key with a different payload returns E4032.""",
        ),
    ),
)

PRODUCT_SPEC = Document(
    doc_id="product-spec",
    title="Ingest Gateway Specification",
    pages=(
        Page(
            1,
            """Ingest Gateway Specification

The ingest gateway accepts documents up to 200 MB per upload and extracts text
for downstream indexing. Extraction runs asynchronously; the API returns a job
identifier immediately.

Supported formats are PDF, DOCX, TXT and HTML. Scanned PDFs are routed through
OCR, which increases processing time by roughly a factor of four.""",
        ),
        Page(
            2,
            """Capacity

Deployment        Worker count    Documents per hour    Max page count
Single node       4               1200                  5000
Cluster small     16              4800                  20000
Cluster large     64              19200                 100000

The single node deployment is intended for evaluation only and has no failover.
Cluster deployments require a shared object store and a message queue.""",
        ),
        Page(
            3,
            """Chunking guidance

The gateway does not chunk. Chunking is the responsibility of the indexing
pipeline, because only that stage knows the retrieval strategy.

Recommended chunk size for prose documents is 1000 characters with a 200
character overlap. Structured documents such as specifications should be chunked
on section boundaries instead, because a table split across two chunks cannot be
reassembled by the language model.""",
        ),
    ),
)

ESCALATION = Document(
    doc_id="escalation",
    title="Support Escalation Matrix",
    pages=(
        Page(
            1,
            """Support Escalation Matrix

Tier one handles order status, refunds up to 25000 INR and password resets.

Tier two handles settlement disputes, integration failures and anything the tier
one agent cannot resolve within one business day.

Tier three handles regulatory complaints and data protection requests.""",
        ),
        Page(
            2,
            """Named contacts

Priya Raghavan is the support operations lead for the India region. She owns the
tier one rota and approves overtime.

Arjun Deshmukh is the on-call engineer for the payments platform. Escalate
integration failures involving E5001 or E5004 directly to him.

Fatima Al Mansoori covers the Gulf region and is the only approver for refunds
above 25000 INR originating from UAE accounts.""",
        ),
    ),
)

DOCUMENTS: tuple[Document, ...] = (
    REFUND_POLICY,
    API_REFERENCE,
    PRODUCT_SPEC,
    ESCALATION,
)


def all_pages() -> list[tuple[str, Page]]:
    """Every page as (doc_id, Page), in corpus order."""
    return [(doc.doc_id, page) for doc in DOCUMENTS for page in doc.pages]
