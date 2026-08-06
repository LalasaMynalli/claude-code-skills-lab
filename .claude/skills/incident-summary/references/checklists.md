# Incident triage checklists

Generic best-practice checklists a senior on-call engineer would run before
declaring a root cause. Evaluate every item against the ticket's own fields
(`description`, `affected_system`, `reported_at`, `resolution_notes`). If a
ticket does not contain evidence for an item, the item's status must be
"Insufficient data" — never invent logs, metrics, or system state that are
not present in the record.

## Category: login-failure

1. Scope: is this a single user, a subset, or all users? Isolated-account
   issues point to credentials/MFA; broad outages point to a shared
   dependency (IdP, auth-service, network).
2. Identity provider / SSO health at the time reported.
3. Authentication service error codes around the reported time (401/403/500).
4. Account state: locked, expired password, disabled, MFA misconfiguration.
5. Recent deployments or config changes to the auth service or login page.
6. Certificate / token expiry (TLS certs, OAuth tokens, SAML signing certs).
7. Rate limiting / WAF rules that could be blocking legitimate logins.
8. Downstream dependency health (user directory, LDAP/AD, database).
9. Recent infrastructure changes (network, DNS, load balancer).
10. Client-side factors (browser/OS-specific) if the issue is isolated.

## Category: app-reset-loop

1. Scope: one instance/device, one platform (iOS/Android/host), or fleet-wide.
2. Crash or error logs: exception type, stack trace, signal (e.g. SIGABRT,
   OOMKilled).
3. Memory utilization / evidence of out-of-memory termination.
4. CPU or resource throttling.
5. Recent deployments, releases, or feature-flag changes correlated with
   onset.
6. Health-check / liveness-probe configuration causing premature restarts.
7. Dependency availability (database, downstream APIs) needed at startup.
8. Disk space / file descriptor limits.
9. Unhandled exceptions in the startup/init code path.
10. Infrastructure events (node restarts, autoscaling, deploys) at the time.

## Category: general (fallback for uncategorized incidents)

1. Scope and business impact (users/systems affected, severity).
2. Timeline: onset time and any changes correlated with it.
3. Monitoring/alerting anomalies at onset.
4. Recent deployments, config, or infrastructure changes.
5. Upstream/downstream dependency health.
6. Comparable past incidents on the same affected system or category.

If a ticket's `category` does not match `login-failure` or
`app-reset-loop`, use the `general` checklist.