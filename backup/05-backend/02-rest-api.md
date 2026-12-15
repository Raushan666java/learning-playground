# REST API contracts

An API contract defines which inputs are accepted, what a successful response looks like, and which errors clients can handle. Start with the resource and its lifecycle before writing handlers.

## Worked example: document ingestion API

| Request | Expected response |
| --- | --- |
| `POST /documents` with valid metadata and indexing queued | `202 Accepted` with a document ID and status URL |
| `GET /documents/{id}` while indexing is pending | `200 OK` with the document's current status |
| `GET /documents/{id}` with an unknown ID | `404 Not Found` |
| `POST /documents` with a missing required field | `422 Unprocessable Content` with field-level validation details in FastAPI |
| Reuse an idempotency key with a different request body | `409 Conflict` if that is the policy specified by the API contract |

A queued job can fail even after the server accepts it. Store that later failure on the status resource. A caller who retries the same request after a timeout should get the existing result if its idempotency key and request fingerprint match. Enforce uniqueness in durable storage so concurrent requests cannot both claim the same key.

## Practice and answer check

Use the [existing CRUD exercise](../placement/05-fastapi/practice/crud-api.py) to review routing, then sketch tests for valid input, a missing required field, an unknown document, and two requests carrying the same idempotency key. For the duplicate case, assert that only one indexing job is durable and both responses refer to the same document.

In an interview, explain why the first response can be `202` even when the final indexing result is unknown. The acceptance response is about the work the server has agreed to process. The status endpoint reports the outcome.
