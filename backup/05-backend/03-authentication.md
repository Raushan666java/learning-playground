# Authentication and authorization

Authentication identifies the caller. Authorization decides whether that caller can perform an action on a particular resource. A valid token establishes identity and claims. The service still needs to check access to each document.

## Worked example: a private document API

Use an authentication dependency to validate the bearer token and extract an identity. Validate the signature, expiry, issuer, and intended audience according to your identity provider. Apply authorization in the service or data layer so the lookup is restricted to resources available to that caller. Apply the same boundary before retrieval in a document Q&A system.

| Scenario | Expected behavior |
| --- | --- |
| No token, an invalid token, or an expired token | Return `401 Unauthorized` and an appropriate authentication challenge |
| Valid token and permission to read the requested document | Return `200 OK` with the document |
| Valid token and denied access | Return `403 Forbidden`, or `404 Not Found` if the API deliberately hides resource existence |
| Document does not exist | Return `404 Not Found` |

Keep tokens out of logs. Use request IDs and safe error categories to debug failures without recording credentials or document text.

## Practice and answer check

Write an access matrix for Priya, who owns a document, and Arun, who has a valid token but lacks access. Include an anonymous request. Test that Priya receives `200`, the anonymous caller receives `401`, and Arun receives the documented denial response. Repeat the denied case through the Q&A endpoint and verify that Arun receives no citation or text from the protected document.

Review [FastAPI authentication and testing questions](../placement/05-fastapi/interview/qa.md) before explaining your design aloud.
