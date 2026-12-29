"""CLI for the incident toolkit."""
import argparse
import sys

from . import core


def main(argv=None):
    parser = argparse.ArgumentParser(prog="incident-toolkit")
    sub = parser.add_subparsers(dest="command", required=True)

    start = sub.add_parser("start", help="declare an incident")
    start.add_argument("title")
    start.add_argument("--severity", default="sev3", choices=core.SEVERITIES)
    start.add_argument("--commander", required=True)
    start.add_argument("--base-dir", default="incidents")

    log = sub.add_parser("log", help="append a timeline entry")
    log.add_argument("folder")
    log.add_argument("message")
    log.add_argument("--kind", default="observation", choices=core.ENTRY_KINDS)

    post = sub.add_parser("postmortem", help="generate postmortem.md")
    post.add_argument("folder")

    args = parser.parse_args(argv)
    if args.command == "start":
        folder = core.start_incident(args.base_dir, args.title,
                                     args.severity, args.commander)
        print(folder)
    elif args.command == "log":
        print(core.log_entry(args.folder, args.message, kind=args.kind))
    elif args.command == "postmortem":
        print(core.render_postmortem(args.folder))
    return 0


if __name__ == "__main__":
    sys.exit(main())
