# Incident Response and Status

## Severity levels

SEV1 is a full outage or data loss affecting many customers. SEV2 is degraded
performance or a partial feature outage. SEV3 is a minor issue with a workaround.
SEV1 incidents page the on-call engineer immediately; SEV3 is handled in business
hours.

## Communication cadence

For SEV1 the status page is updated within 15 minutes of detection and then every 30
minutes until resolution. Affected customers receive email updates. A public
post-incident review is published within five business days.

## Status page

The status page at status.acme-cloud.example reports per-region and per-service
health. It is hosted outside the primary infrastructure so that it remains available
during an outage. Subscribers can receive updates by email, RSS or webhook.

## Maintenance windows

Scheduled maintenance occurs on the first Sunday of each month between 02:00 and
04:00 UTC. Customers are notified at least seven days in advance. Maintenance that
requires downtime is announced separately and is limited to four hours.

## Credits for downtime

Enterprise contracts include a 99.9 percent monthly uptime commitment. If uptime
falls below that threshold, service credits are issued automatically: 10 percent of
the monthly fee for uptime between 99.0 and 99.9 percent, and 25 percent below 99.0
percent. Credits must be claimed within 30 days of the affected month.
