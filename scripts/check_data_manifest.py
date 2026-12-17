"""Compare the chapter manifest with the templates without accessing WRDS."""

import argparse
from html import escape
import json
from pathlib import Path
import re
import tomllib

ROOT = Path(__file__).resolve().parents[1]
LOAD_PARQUET = re.compile(
    r'load_parquet\(\s*(?:table\s*=\s*)?"(\w+)"\s*,\s*(?:schema\s*=\s*)?"(\w+)"'
)


def check_guide(manifest, write):
    """Keep the offline chapter picker in sync with the manifest."""
    page = ROOT / "docs" / "index.html"
    html = page.read_text(encoding="utf-8")
    option = re.compile(r'<option value="([\w-]+)"(?: data-tables="[^"]*")?>')
    if option.findall(html) != list(manifest["chapters"]):
        raise SystemExit("Check the chapters and their order in docs/index.html.")

    def render(match):
        chapter = match[1]
        tables = set(manifest["chapters"][chapter])
        tables.update(manifest.get("helpers", {}).get(chapter, []))
        names = escape(" ".join(sorted(tables)))
        attr = f' data-tables="{names}"' if names else ""
        return f'<option value="{chapter}"{attr}>'

    updated = option.sub(render, html)
    if updated != html:
        if not write:
            raise SystemExit("Refresh the WRDS lists with uv run scripts/check_data_manifest.py --write-guide")
        page.write_text(updated, encoding="utf-8")


def scan(manifest, write_guide=False):
    """Compare the manifest with literal load_parquet calls in the templates."""
    chapters = manifest["chapters"]
    found = {}
    for qmd in ROOT.glob("*.qmd"):
        calls = LOAD_PARQUET.findall(qmd.read_text(encoding="utf-8"))
        found[qmd.stem] = sorted({f"{schema}.{table}" for table, schema in calls})
    drift = {
        c: {"manifest": chapters.get(c), "templates": found.get(c)}
        for c in sorted(chapters.keys() | found.keys())
        if chapters.get(c) != found.get(c)
    }
    unknown = manifest.get("helpers", {}).keys() - chapters.keys()
    if unknown:
        drift["unknown helper chapters"] = sorted(unknown)
    used = {
        t
        for key in ("chapters", "helpers")
        for tables in manifest.get(key, {}).values()
        for t in tables
    }
    downloads = {t for group in manifest["wrds"] for t in group["tables"]}
    if used != downloads:
        drift["wrds"] = {
            "missing": sorted(used - downloads),
            "unused": sorted(downloads - used),
        }
    if drift:
        print(json.dumps(drift, indent=2))
        return 1
    check_guide(manifest, write_guide)
    print("data_manifest.toml matches the templates and the chapter guide.")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-guide", action="store_true",
                        help="Refresh the WRDS table lists in docs/index.html.")
    args = parser.parse_args()
    with (ROOT / "data_manifest.toml").open("rb") as file:
        raise SystemExit(scan(tomllib.load(file), args.write_guide))
