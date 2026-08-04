"""soarlite command line."""
import argparse
import json
import sys

from soarlite import config
from soarlite.dedup import Store
from soarlite.integrations.ticketing import Ticketing
from soarlite.runner import Context, process_alert


def build_context(dry_run):
    cfg = config.load_config()
    # dry runs use a throwaway store so they never change real de-dup state
    store = Store(":memory:") if dry_run else Store(config.state_path())
    ticketing = None if dry_run else Ticketing(cfg["ticketing"])
    return Context(config=cfg, store=store, ticketing=ticketing, dry_run=dry_run)


def cmd_replay(args):
    ctx = build_context(args.dry_run)
    with open(args.file) as fh:
        for line in fh:
            line = line.strip()
            if line:
                process_alert(json.loads(line), ctx)


def cmd_ingest(args):
    ctx = build_context(args.dry_run)
    process_alert(json.load(sys.stdin), ctx)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="soarlite")
    sub = parser.add_subparsers(dest="cmd", required=True)
    rp = sub.add_parser("replay", help="process a JSON-lines file of alerts")
    rp.add_argument("file")
    rp.add_argument("--dry-run", action="store_true", help="print actions without performing them")
    rp.set_defaults(func=cmd_replay)
    ing = sub.add_parser("ingest", help="process one alert from stdin")
    ing.add_argument("--dry-run", action="store_true")
    ing.set_defaults(func=cmd_ingest)
    args = parser.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()
