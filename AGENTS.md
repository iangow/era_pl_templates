# Helping a reader set up the chapter templates

These are the Quarto templates for the [Python Polars edition of Empirical Research in Accounting](https://iangow.github.io/era_pl_book/).
A reader works on their computer, usually one chapter at a time.
They run the book's code, write their own answers in a `.qmd` file and check the resulting PDF for class or independent study.

## Start where the reader is

- Use the chapter in the request. If none is specified, start with Chapter 2.
  Find the chapter number, title and filename in the [chapter picker](https://raw.githubusercontent.com/iangow/era_pl_templates/main/docs/index.html).
  The [whole-book shortcut](https://iangow.github.io/era_pl_templates/#all-data) is separate from the chapter picker. Omit `--chapter` to use it.
  Chapter 1 is the introduction. The first template is `py-intro.qmd`.
- If you can work in the reader's folder, check the available tools and files first.
  If you're helping in a chat, ask which operating system they use and how far they've got.
  Give one step at a time and say what success looks like.
  Never claim you've run a check on a computer you can't access.
- Preserve existing work. Reuse the reader's templates folder if they have one.
  Keep any fresh download separate. Don't overwrite answers, PDFs, settings or data.
  For setup, leave exercise cells to the reader. Don't submit anything.
- Keep credentials and data local. Never request, display or upload passwords,
  `.env`, PostgreSQL password files or licensed data. Ask for a redacted error message if needed.

## First success on a new computer

1. [Download the whole project](https://github.com/iangow/era_pl_templates/archive/refs/heads/main.zip) and extract it.
   Open the folder containing `pyproject.toml` and `py-intro.qmd` in [Positron](https://positron.posit.co/download.html).
   No Git account or separate Python installation is required.
2. Check `uv --version`. If needed, use the [official uv installer](https://docs.astral.sh/uv/getting-started/installation/) for the reader's operating system and restart Positron.
   Run `uv sync` in the project's Terminal, outside the Python console. The project installs GitHub development archives of `era-py` (>= 0.0.43.dev0) and `db2pq` (>= 0.6.0.dev0); these APIs are not yet on PyPI. The TOML parser is installed automatically. Select the project's `.venv` interpreter and restart an existing Python session after updating.
3. Check `uv run era-data check --chapter py-intro --json`. Chapter 2 needs no WRDS account or `.env`.
   Have the reader replace `Put your name here` in `py-intro.qmd` locally, save and click **Preview**.
   Positron includes Quarto. If the CLI is on PATH, `uv run quarto render py-intro.qmd` also works.
   If the command isn't found, try Preview in Positron first. The Python package named `quarto` doesn't install the CLI.
4. Confirm that `py-intro.pdf` opens and shows the reader's name and a plot of Australian banks on the first page.
   They needn't send the PDF to you. If this was a setup check, continue to the assigned chapter.
   If they already have a working setup, skip this trial.

## One-time data setup

- For one chapter, use the filename without `.qmd`, for example `pead` for Chapter 14.
  `era_pl.check_data()`, `fetch_data()` and `update_data()` provide the same operations in Python and delegate to the generic `db2pq` manifest API. Chapter keys are exact; no filename normalization is performed.
  Read [data_manifest.toml](https://raw.githubusercontent.com/iangow/era_pl_templates/main/data_manifest.toml), including `[helpers]`.
  If both lists are empty, skip WRDS. Some chapters use the web or data bundled with `era-py`.
- For a [first download](https://iangow.github.io/era_pl_templates/#download), suggest `DATA_DIR=./data`
  in the project's `.env`. This keeps the files in a data folder inside the templates folder.
  If the reader followed the guide before, have them reopen the same templates folder
  and keep their existing settings. Use the chapter check to find out which files they have.
  No WRDS login is needed to check or use local files.
- For troubleshooting use `uv run era-data doctor --json`.
  This is an offline report of settings, including whether a matching password entry exists.
  It doesn't check that the login works. Don't ask the reader to share private settings.
- Only if downloads are needed, have the reader set `WRDS_ID` in the same `.env` and run
  `uv run era-data setup` in their own terminal. They enter the password locally if prompted.
  Never enter a password for them. This command leaves existing entries alone and downloads nothing.
- For "all chapters", check with `uv run era-data check --json` and, only if requested,
  fetch missing tables with `uv run era-data fetch`. Confirm the result with another check.
  Explain that each template still produces a separate PDF. Don't render every chapter as a setup test.

## Working through a chapter

- Read the notes at the top of the assigned template.
  List the WRDS tables for that chapter, including helper tables, and give the exact command to run.
  For Chapter 22, for example, use `uv run era-data check --chapter rdd`.
  Add `--json` when checking the files yourself.
  This is offline. Inspect `missing` and `unreadable` (exit 1 for either).
  Leave unreadable files intact. If `DATA_DIR` is unset or files are missing, check whether
  the reader has already downloaded them. If so, have them run `uv run era-data folder`
  in their own terminal, select the folder and confirm the change to `.env`.
  They can add `--manual` to type the path. Repeat the chapter check before suggesting a download.
- If files are missing, explain what's needed. With no WRDS access, suggest a chapter that needs none.
  Never fabricate or source substitute data.
  Preview destinations offline with `uv run era-data fetch --chapter <chapter> --dry-run`.
  Only download when requested. `uv run era-data fetch --chapter <chapter>` fetches missing files.
  `update` also refreshes older files. Neither command prompts. Don't automatically force or update.
- Beyond OLS (`glms.qmd`) downloads the 10X Summaries and SEC indexes separately.
  Explain the `USER_AGENT` setting and check with the reader before starting those downloads.
- Open the assigned template. Run cells in order, respecting optional and slow sections.
  Render just that file with Preview or `uv run quarto render <chapter>.qmd`.
  Check that the saved answers and any results they refer to appear in the PDF.
  For class, follow the instructor's directions. If both files are requested,
  identify the matching `.pdf` and `.qmd`. Never suggest sending the templates folder,
  `.env` or data. Remind the reader that hidden code is still in the source.
  For independent study, suggest one question with a result the reader can check.
  Keep both files together and reopen the `.qmd` to continue.
  If blocked, state the first failing step and the next action.

## Maintaining the templates

Use `uv run` for project commands. After changing a `load_parquet(...)` call, run
`uv run scripts/check_data_manifest.py` and update `data_manifest.toml` if needed.
Record additional tables read inside `era_pl` under `[helpers]`.
After editing the manifest, run `uv run scripts/check_data_manifest.py --write-guide`
to update the table lists in `docs/index.html`. The regular check also verifies those lists.
Never commit `.env`, credentials, data or student work.
