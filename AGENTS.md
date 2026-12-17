# Notes for coding agents

These are Quarto templates for the Python Polars edition of *Empirical
Research in Accounting*. Each `<chapter>.qmd` is self-contained and renders to
PDF. A reader works through one template at a time.

## Environment

- `uv sync` creates `.venv`. Run everything through `uv run ...` so the pinned
  packages are used, not the system Python.
- Render one template with `uv run quarto render <chapter>.qmd`.
- Code cells assume they run top to bottom. Do not run a cell in isolation.

## Data

- `data_manifest.toml` is the single list of the Parquet tables each template
  loads from `DATA_DIR`. Read it before running a chapter.
- `uv run era-data check --chapter <chapter> --json`
  uses `db2pq check` offline. Inspect `missing` and `unreadable` in its JSON
  report. Either condition gives exit code 1. Run it before rendering.
- The `[chapters]` lists come from the `load_parquet(...)` calls in each
  template. Record additional tables read inside `era_pl` under `[helpers]`.
- Chapters with no entries in either list need no local Parquet data.
  Small data sets from the book ship with the `era-py` package and load with
  `era_pl.load_data(...)`.
- Downloading needs a WRDS account. If the user has none, do not look for the
  data elsewhere and do not fabricate stand-in files. Report the missing
  tables and work on the chapters that need none.
- `uv run era-data fetch` downloads missing WRDS tables. Use
  `uv run era-data update` to refresh older files as well. Both commands
  accept `--chapter <chapter>`. Add `--dry-run` to preview destinations
  offline. The CLI never prompts. Stop if credentials are missing. Do not
  retry with `--force` automatically.
- For Beyond OLS, the template downloads the 10X Summaries and the SEC
  indexes separately. See the note at the top of `glms.qmd`.

## Files not to touch or commit

- `.env` holds `WRDS_ID` and `DATA_DIR`. Never commit it and never print a
  password or the contents of `~/.pgpass`.
- Parquet files under `DATA_DIR` are licensed data. Do not copy them into the
  repository, into an issue or into a chat.

## Editing a template

- Exercises are for the reader to answer. Do not fill them in unless asked.
- After changing a `load_parquet(...)` call, run
  `uv run scripts/check_data_manifest.py` and update
  `data_manifest.toml` if it reports a difference.
