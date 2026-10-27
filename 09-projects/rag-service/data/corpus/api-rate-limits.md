# API Rate Limits

Every API key is subject to a token bucket rate limiter evaluated per second.

## Default limits

Starter keys allow 20 requests per second with a burst of 40. Growth keys allow 100
requests per second with a burst of 200. Enterprise limits are negotiated and are
typically between 500 and 5000 requests per second.

## Response headers

Every response includes X-RateLimit-Limit, X-RateLimit-Remaining and
X-RateLimit-Reset. The reset value is a Unix timestamp in seconds. When a request is
rejected the API returns HTTP 429 with a Retry-After header indicating how many
seconds the client should wait.

## Retry strategy

Clients should retry 429 and 5xx responses with exponential backoff and full jitter,
starting at 200 milliseconds and capping at 30 seconds. Retries must be idempotent;
POST requests that create resources should send an Idempotency-Key header so a retry
does not create a duplicate.

## Batch endpoints

The batch endpoint accepts up to 100 items per request and counts as a single request
against the rate limit. Batch responses may return partial success; check the per-item
status field rather than the top-level HTTP code.

## Raising limits

Limit increases are requested from the console under Settings, then API. Requests are
reviewed within two business days. Temporary bursts for a launch can be arranged with
at least five business days notice.
