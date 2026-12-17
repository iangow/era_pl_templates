"""Compare the chapter manifest with the templates without accessing WRDS."""

import json
from pathlib import Path
import re
import tomllib

ROOT = Path(__file__).resolve().parents[1]
LOAD_PARQUET = re.compile(
    r'load_parquet\(\s*(?:table\s*=\s*)?"(\w+)"\s*,\s*(?:schema\s*=\s*)?"(\w+)"'
)


def scan(manifest):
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
    print(
        json.dumps(drift, indent=2)
        if drift
        else "data_manifest.toml matches the templates."
    )
    return int(bool(drift))


if __name__ == "__main__":
    with (ROOT / "data_manifest.toml").open("rb") as file:
        raise SystemExit(scan(tomllib.load(file)))
