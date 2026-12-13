ROOT = "https://github.com/Raushan666java/learning-playground/blob/main/"

LESSONS = {
    "kadane": {
        "title": "Kadane’s algorithm",
        "track": "Python and DSA",
        "link": ROOT + "03-dsa/01-arrays-strings/day04-prefix-sum-kadane.md",
        "objective": "Find the maximum sum of a contiguous subarray.",
        "practice": (
            ("For [4, -1, 2], what is the maximum subarray sum?", 5, "Keeping the whole run gives 4 − 1 + 2 = 5."),
            ("For [3, -5, 6], what is the maximum subarray sum?", 6, "The running sum before 6 is negative, so start a new subarray at 6."),
        ),
        "review": (
            ("For [-5, -2, -8], what is the maximum nonempty subarray sum?", -2, "For all-negative input, pick the largest element, not zero."),
            ("For [2, -4, 5, -1, 2], what is the maximum subarray sum?", 6, "Restart at 5 and keep [5, -1, 2], which sums to 6."),
        ),
    },
    "sql": {
        "title": "Counting rows with LEFT JOIN",
        "track": "SQL",
        "link": "https://mangokite.pages.dev/ai-engineering-placement/02-sql-and-databases/03-joins",
        "objective": "Keep unmatched parent rows and count only real child rows.",
        "practice": (
            ("A department has no matches in a LEFT JOIN. What does COUNT(employee.id) return?", 0, "COUNT(column) ignores the NULL in the unmatched row."),
            ("For that same unmatched department, what does COUNT(*) return?", 1, "The left join emits one result row, even without an employee."),
        ),
        "review": (
            ("Three customers have 2, 0, and 1 orders. How many rows does customers LEFT JOIN orders produce?", 4, "The result has 2 + 1 + 1 rows, including an unmatched customer row."),
            ("After grouping that join by customer, what is the sum of COUNT(orders.id) across the groups?", 3, "The unmatched row adds zero to COUNT(orders.id)."),
        ),
    },
    "api": {
        "title": "HTTP responses and API contracts",
        "track": "Backend",
        "link": ROOT + "05-backend/02-rest-api.md",
        "objective": "Choose status codes that communicate the outcome to clients.",
        "practice": (
            ("An ingestion job was accepted and queued. Which HTTP status fits?", 202, "202 Accepted means processing is pending."),
            ("A request looks up a document that cannot be found. Which HTTP status fits?", 404, "404 means the requested resource was not found."),
        ),
        "review": (
            ("An upload completes and creates a document resource synchronously. Which HTTP status fits?", 201, "201 Created describes a newly created resource."),
            ("Our API contract rejects reuse of an idempotency key with a different request body. Which HTTP status does the lesson specify?", 409, "409 Conflict signals the request clashes with the existing key binding."),
        ),
    },
}
