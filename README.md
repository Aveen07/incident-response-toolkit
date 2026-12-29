# incident-response-toolkit

Small, sharp tools for the first hour of an incident and the week after:
start a timeline, append timestamped entries as you learn things, and turn
the timeline into a blameless postmortem skeleton when the dust settles.

This is tooling, not alerting: no dashboards, no paging integrations, just
the record-keeping that makes incidents reviewable.

## Workflow

```bash
# 1. declare: creates incidents/2026-12-29-checkout-latency/ with timeline.md
python3 -m incident_toolkit start "Checkout latency" --severity sev2 --commander aveen

# 2. during: append entries (UTC timestamps added for you)
python3 -m incident_toolkit log incidents/2026-12-29-checkout-latency "p95 latency above SLO"
python3 -m incident_toolkit log incidents/2026-12-29-checkout-latency "rolled back deploy 4821" --kind mitigation

# 3. after: generate postmortem.md from the timeline
python3 -m incident_toolkit postmortem incidents/2026-12-29-checkout-latency
```

## Severity guide

See [docs/severity-matrix.md](docs/severity-matrix.md) — what sev1–sev4
mean, who gets paged, and how fast updates are expected.

## Design choices

- **Plain Markdown on disk.** Timelines live in git next to the code they
  describe; no database, no vendor lock-in.
- **Append-only timeline.** Entries are never edited by the tool, so the
  record of what you knew and when stays honest.
- **Blameless by construction.** The postmortem template asks about
  systems and signals, never "who caused it".

## Tests

```bash
python3 -m unittest discover -s tests -p 'test_*.py'
```

Personal portfolio project.
