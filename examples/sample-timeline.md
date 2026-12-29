# Incident: Checkout latency

- Severity: sev2
- Incident commander: aveen
- Declared: 2026-12-29 14:05 UTC

## Timeline

- 14:05 UTC [observation] Incident declared.
- 14:07 UTC [observation] p95 checkout latency 4x baseline after deploy 4821.
- 14:12 UTC [decision] Roll back deploy 4821 rather than hot-fix forward.
- 14:19 UTC [mitigation] Rollback complete; latency returning to baseline.
- 14:31 UTC [communication] Posted all-clear to status page.
