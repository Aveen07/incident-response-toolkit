# Severity matrix

| Severity | Meaning | Response | Updates |
|---|---|---|---|
| sev1 | Customer-facing outage or data loss risk | Page on-call + incident commander immediately | Every 30 minutes |
| sev2 | Major degradation, workaround may exist | Page on-call | Every hour |
| sev3 | Minor degradation, limited blast radius | Ticket + business-hours response | Daily |
| sev4 | Cosmetic or internal-only | Backlog | As needed |

Rules of thumb:

- When in doubt, declare one level higher. Downgrading is cheap; discovering
  a sev1 was filed as sev3 is not.
- Severity describes impact, not effort. A hard fix for a small impact is
  still sev3.
- The incident commander owns communication; responders own the fix. One
  person can hold both roles on small incidents, but say so out loud.
