# Data Retention and Deletion

## Default retention

Workspace data is retained for as long as the subscription is active. After
cancellation, data remains recoverable for 30 days, after which it is queued for
permanent deletion.

## Backups

Encrypted backups are taken every six hours and retained for 35 days. Backups are
stored in the same region as the workspace and are never transferred across regions
without a written request.

## Deleting a workspace

A workspace can be deleted immediately from Settings, then Danger zone. Deletion
requires typing the workspace name and confirming with a second factor. Once
confirmed, the workspace enters a 7-day grace period during which support can restore
it. After the grace period the data cannot be recovered.

## Right to erasure requests

Requests under GDPR Article 17 are processed within 30 days. Erasure removes primary
records, derived indexes and cached embeddings. Backup copies expire naturally within
the 35-day backup window and are not selectively edited.

## Data residency

Workspaces can be pinned to the EU, US or India region at creation time. The region
cannot be changed after creation; migrating regions requires exporting and importing
into a new workspace.
