"""Check or update the templates' WRDS tables with the db2pq CLI.

    uv run scripts/download_wrds_tables.py
    uv run scripts/download_wrds_tables.py --dry-run
    uv run scripts/download_wrds_tables.py --check --json
"""

import argparse
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

from db2pq.inventory import data_dir_info, pq_check

ROOT = Path(__file__).resolve().parents[1]
LOAD_PARQUET = re.compile(
    r'load_parquet\(\s*(?:table\s*=\s*)?"(\w+)"\s*,\s*(?:schema\s*=\s*)?"(\w+)"'
)


def scan(chapters):
    """Compare the manifest with literal load_parquet calls in the templates."""
    found = {}
    for qmd in ROOT.glob("*.qmd"):
        calls = LOAD_PARQUET.findall(qmd.read_text(encoding="utf-8"))
        found[qmd.stem] = sorted({f"{schema}.{table}" for table, schema in calls})
    drift = {
        c: {"manifest": chapters.get(c), "templates": found.get(c)}
        for c in sorted(chapters.keys() | found.keys())
        if chapters.get(c) != found.get(c)
    }
    print(json.dumps(drift, indent=2) if drift else "data_manifest.toml matches the templates.")
    return int(bool(drift))


def db2pq(*args):
    return subprocess.run([sys.executable, "-m", "db2pq", *args]).returncode


def main(argv=None):
    with (ROOT / "data_manifest.toml").open("rb") as file:
        manifest = tomllib.load(file)
    chapters = manifest["chapters"]
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--chapter", action="append", choices=chapters, metavar="NAME",
        help="Template name without .qmd, e.g. pead. Repeat for several.",
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Check local Parquet files.")
    mode.add_argument("--dry-run", action="store_true", help="Preview updates offline.")
    mode.add_argument("--scan", action="store_true", help="Compare the manifest with the templates.")
    parser.add_argument("--json", action="store_true", help="With --check, print JSON.")
    args = parser.parse_args(argv)
    if args.json and not args.check:
        parser.error("--json requires --check")
    if args.scan:
        return scan(chapters)

    groups = manifest["wrds"]
    wrds = [t for group in groups for t in group["tables"]]
    tables = wrds
    if args.chapter:
        helpers = manifest.get("helpers", {})
        wanted = {t for c in args.chapter for t in chapters[c] + helpers.get(c, [])}
        tables = [t for t in wrds if t in wanted] + sorted(wanted.difference(wrds))

    # The CLI requires at least one table. Some chapters need no local data.
    if not tables:
        if args.json:
            print(json.dumps({**pq_check([]), "unreadable": []}))
        else:
            print("No local Parquet tables required.")
        return 0

    if not args.dry_run and data_dir_info()["source"] == "cwd":
        parser.error("Set DATA_DIR in .env first. See .env.example.")
    if args.check:
        flags = ["--json"] if args.json else []
        return db2pq("check", *tables, *flags)

    for name in sorted(set(tables).difference(wrds)):
        print(f"not a WRDS download, skipped: {name}", file=sys.stderr)
    flags = ["--dry-run"] if args.dry_run else []
    status = 0
    for group in groups:
        selected = [t for t in group["tables"] if t in tables]
        if selected:
            code = db2pq("update", *selected, *group.get("options", []), *flags)
            # Exit 1 reports individual table failures. Exit 2 stops the update.
            if code not in (0, 1):
                return code
            status = max(status, code)
    return status


if __name__ == "__main__":
    raise SystemExit(main())
