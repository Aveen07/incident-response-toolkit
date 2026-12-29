"""Core logic: incident folders, timeline entries, postmortem rendering."""
import os
import re
from datetime import datetime, timezone

SEVERITIES = ("sev1", "sev2", "sev3", "sev4")
ENTRY_KINDS = ("observation", "action", "mitigation", "decision", "communication")


def slugify(title):
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    if not slug:
        raise ValueError("title must contain letters or digits")
    return slug


def now_utc():
    return datetime.now(timezone.utc)


def start_incident(base_dir, title, severity, commander, when=None):
    if severity not in SEVERITIES:
        raise ValueError(f"severity must be one of {SEVERITIES}")
    when = when or now_utc()
    folder = os.path.join(base_dir, f"{when:%Y-%m-%d}-{slugify(title)}")
    os.makedirs(folder, exist_ok=False)
    with open(os.path.join(folder, "timeline.md"), "w") as fh:
        fh.write(f"# Incident: {title}\n\n")
        fh.write(f"- Severity: {severity}\n")
        fh.write(f"- Incident commander: {commander}\n")
        fh.write(f"- Declared: {when:%Y-%m-%d %H:%M} UTC\n\n")
        fh.write("## Timeline\n\n")
        fh.write(f"- {when:%H:%M} UTC [observation] Incident declared.\n")
    return folder


def log_entry(folder, message, kind="observation", when=None):
    if kind not in ENTRY_KINDS:
        raise ValueError(f"kind must be one of {ENTRY_KINDS}")
    if not message.strip():
        raise ValueError("message must not be empty")
    when = when or now_utc()
    line = f"- {when:%H:%M} UTC [{kind}] {message.strip()}\n"
    with open(os.path.join(folder, "timeline.md"), "a") as fh:
        fh.write(line)
    return line.strip()


def read_timeline(folder):
    with open(os.path.join(folder, "timeline.md")) as fh:
        return fh.read()


def parse_header(timeline):
    header = {}
    for line in timeline.splitlines():
        match = re.match(r"# Incident: (.+)", line)
        if match:
            header["title"] = match.group(1)
        match = re.match(r"- (Severity|Incident commander|Declared): (.+)", line)
        if match:
            header[match.group(1).lower().replace(" ", "_")] = match.group(2)
    return header


def timeline_entries(timeline):
    return [line for line in timeline.splitlines()
            if re.match(r"- \d{2}:\d{2} UTC \[", line)]


def render_postmortem(folder):
    timeline = read_timeline(folder)
    header = parse_header(timeline)
    entries = timeline_entries(timeline)
    lines = [
        f"# Postmortem: {header.get('title', 'Untitled incident')}",
        "",
        f"- Severity: {header.get('severity', 'unknown')}",
        f"- Incident commander: {header.get('incident_commander', 'unknown')}",
        f"- Declared: {header.get('declared', 'unknown')}",
        "",
        "## Summary",
        "",
        "_What happened, in three sentences a new joiner could follow._",
        "",
        "## Customer impact",
        "",
        "_Who was affected, for how long, and how we know._",
        "",
        "## Timeline",
        "",
        *entries,
        "",
        "## What went well",
        "",
        "- ",
        "",
        "## What went poorly",
        "",
        "- ",
        "",
        "## Where we got lucky",
        "",
        "- ",
        "",
        "## Action items",
        "",
        "| Action | Owner | Due |",
        "|---|---|---|",
        "| | | |",
        "",
        "_Blameless rule: describe systems, signals, and decisions — not people._",
        "",
    ]
    path = os.path.join(folder, "postmortem.md")
    with open(path, "w") as fh:
        fh.write("\n".join(lines))
    return path
