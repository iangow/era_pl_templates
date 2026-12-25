# Chapter templates for Empirical Research in Accounting

**[Start here](https://iangow.github.io/era_pl_templates/)** · [Download all templates (ZIP)](https://github.com/iangow/era_pl_templates/archive/refs/heads/main.zip) · [Read the book](https://iangow.github.io/era_pl_book/)

These templates accompany the Python Polars edition of *Empirical Research in Accounting: Tools and Methods*.
Download the folder once and keep your work in it.
You can also open `docs/index.html` in your browser from the unzipped folder.

## One-time setup

You can ask an AI assistant for help with setup. If you are taking a course, check its AI policy first.
For example, paste this request, changing the chapter number as needed.

> Help me set up the Chapter 2 template on my computer using https://raw.githubusercontent.com/iangow/era_pl_templates/main/AGENTS.md

If the assistant can't open the link, paste [the instructions](AGENTS.md) into the chat.
Keep passwords, `.env` and licensed data private.

### Steps 1 to 5 · Make your first PDF

1. [Download the ZIP file](https://github.com/iangow/era_pl_templates/archive/refs/heads/main.zip) and unzip it. Keep any previous work in a separate folder.
2. Install [Positron](https://positron.posit.co/download.html) and [uv](https://docs.astral.sh/uv/getting-started/installation/).
3. In Positron, choose **File → Open Folder** and select the folder containing `pyproject.toml` and `py-intro.qmd`.
4. Choose **Terminal → New Terminal** and run `uv sync`. If asked to select Python, choose this folder's `.venv`.
5. Open `py-intro.qmd`, enter your name, save and click **Preview**.
   Look for your name and a plot of Australian banks on the first page of `py-intro.pdf`.

The project installs the GitHub development versions of `era-py` and `db2pq`
automatically through `uv sync`. The chapter data API requires `era-py`
version 0.0.43.dev0 or later and `db2pq` version 0.6.0.dev0 or later; these
updates are not yet on PyPI.
There is no separate TOML-parser installation. If you update an existing
checkout, run `uv sync` again and restart its Python session.

**You can stop here for Chapters 2–5, 9, 17, 18 and 20.**
These templates use no WRDS tables. Chapter 9 needs an internet connection.

### Step 6: Set up WRDS downloads

In Positron, create a text file called `.env` in the same folder as `pyproject.toml`.
Copy these two lines, replace `your_wrds_username` with your WRDS username and save the file.
If you already have a `.env` file, add only the lines that are missing.

```env
DATA_DIR=./data
WRDS_ID=your_wrds_username
```

Leave the first line as it is. The downloader will create a folder called `data` in your templates folder.
Choose **Terminal → New Terminal** in Positron and run

```bash
uv run era-data setup
```

If prompted, enter your WRDS PostgreSQL password in the terminal.
It is saved in your [PostgreSQL password file](https://iangow.github.io/db2pq/authentication.html).
Keep passwords out of `.env`. This step doesn't download any tables.

### Step 7: Get data from WRDS

To [get the WRDS tables for all chapters](https://iangow.github.io/era_pl_templates/#all-data), run

```bash
uv run era-data fetch
```

This downloads only missing tables. Allow time for the first download.
If you prefer to get the data one chapter at a time, skip this command and use the chapter instructions below.

### I already have the data on my computer

If you still have the templates folder you used for your earlier downloads, open it and keep your existing `.env`.
You can skip Steps 6 and 7 and [check the files for your chapter](#working-through-a-chapter) without connecting to WRDS.
If you have a fresh copy of the templates or the check looks in the wrong folder, run `uv run era-data folder`.
Choose the folder containing the schema folders (such as `comp` and `crsp`), confirm the change and repeat the check.

### Beyond OLS

The whole-book download includes all the WRDS data for [Chapter 23](glms.qmd).
The chapter itself downloads the Loughran-McDonald 10X Summaries and any missing quarterly SEC indexes.
Before running it, add a line such as `USER_AGENT="Your organization your_name@example.org"` to `.env`, substituting your own details.
You can rerun the chapter after an interruption. It reuses the Parquet files already saved.

If Google Drive limits downloads, try again later or download the
[1993–2023 CSV](https://drive.google.com/file/d/1puReWu4AMuV0jfWTrrf8IbzNNEU6kfpo/view)
in your browser. Save the file as `glms/lm_10x_summary.csv` under `DATA_DIR` and rerun the chapter.
If you have set `RAW_DATA_DIR`, save the CSV under that directory instead.

<a id="before-each-class"></a>

## Working through a chapter

For a class, check which questions your instructor has assigned and when your work is due.
If you are studying on your own, start with one question. Write down what you expect and check it against the chapter or the output of your code.
For example, in Chapter 2, try Exercise 1 and compare your function with the built-in Polars method.

1. Find your chapter in the [guide](https://iangow.github.io/era_pl_templates/#chapter) and open its `.qmd` file in Positron.
   Replace `Put your name here` with your name.
2. If your chapter uses WRDS data, check the local files in Positron's Terminal.
   For example, for Chapter 22 run `uv run era-data check --chapter rdd`.
   If any tables are missing, follow the instructions in the terminal and repeat the check.
   If a file is unreadable, keep it and ask for help before replacing it.
3. Read the chapter and run its code on your computer.
   Write your answers under the questions. Put Python in the blank code cells and prose outside them.
4. Save the file and click **Preview**. Check your name, answers and results in the PDF.

**For a class**, submit only the files your instructor requests.
If both are required for Chapter 22, for example, submit `rdd.pdf` and `rdd.qmd`.
Never send the whole folder, your `.env` file or the data.
Check both files for your WRDS username or password. Code hidden in the PDF is still in the `.qmd` file.
If you find either, remove it from the source and make the PDF again.

**Studying on your own?** Explain the result in your own words and note what you still want to check.
Keep the two files together. Reopen the `.qmd` file to try another example and click **Preview** to update the PDF.

### Checking and updating data

The [Get data for all chapters](https://iangow.github.io/era_pl_templates/#all-data) shortcut works regardless of the chapter you select.
You can also use the same chapter operations in Python:

```python
from era_pl import check_data, fetch_data, update_data

files = check_data("pead")
preview = fetch_data("pead", dry_run=True)
# Download only when requested: fetch_data("pead")
# Refresh only when requested: update_data("pead", archive=True)
```

These functions and `era-data` use `db2pq`'s shared manifest API. Use exact
chapter stems; the generic `db2pq` API also supports projects without chapters.

Use `uv run era-data check` to inspect all the files offline.
Use `uv run era-data update` to refresh older tables as well as download missing ones.
Set `DB2PQ_ARCHIVE=1` in `.env` to keep previous versions.
Use `--chapter` with `check`, `fetch` or `update` to select a chapter.
Add `--dry-run` to `fetch` or `update` to preview downloads offline.

### Troubleshooting

Run `uv run era-data doctor` to check the data folder, WRDS username setting and password file entry offline.
This gives the same report as `db2pq doctor`. Only a connection to WRDS can confirm your login.

If `db2pq` reports `unknown_source_date` for `crsp.dseexchdates`, check your existing file first.
To replace it and archive the previous version, run `uv run db2pq update crsp.dseexchdates --force --archive`.

If Positron does not appear to use the correct Python interpreter, run the following in Positron's Python console:

```python
import sys
sys.executable
```

You should see a path ending in `.venv/bin/python` on macOS or Linux, or `.venv\Scripts\python.exe` on Windows.

Positron may label the interpreter using the project name from [`pyproject.toml`](pyproject.toml), such as `era-pl-templates`, even when it is correctly using the `.venv` in your own folder.

If Positron's preview does not use the Python interpreter in `.venv`, you can render from the terminal instead.
For example, on macOS or Linux:

```bash
QUARTO_PYTHON=./.venv/bin/python uv run quarto preview py-intro.qmd
```

On Windows PowerShell, use:

```powershell
$env:QUARTO_PYTHON = ".venv\Scripts\python.exe"
uv run quarto preview py-intro.qmd
```

### Optional: Work with Jupyter instead of Positron

If you use another editor, install Quarto from <https://quarto.org/docs/get-started/>.

If you prefer to work with a notebook instead of editing the Quarto source directly, run the following command from a terminal in the project root:

```bash
uv run quarto convert py-intro.qmd
```

This command creates `py-intro.ipynb` in the project root.

You can then open the notebook in JupyterLab with:

```bash
uv run jupyter lab py-intro.ipynb
```

## Templates

<details>
<summary>See all 25 template filenames by part</summary>

### Part I: Foundations

| Chapter | Template |
|---------|----------|
| The basics of data analysis | [py-intro.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/py-intro.qmd) |
| Regression fundamentals | [reg-basics.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/reg-basics.qmd) |
| Causal inference | [causal-inf.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/causal-inf.qmd) |
| Statistical inference | [stat-inf.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/stat-inf.qmd) |
| Financial statements: A first look | [fin-state.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/fin-state.qmd) |
| Linking databases | [identifiers.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/identifiers.qmd) |
| Financial statements: A second look | [fin-state-reprise.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/fin-state-reprise.qmd) |
| Importing data | [web-data.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/web-data.qmd) |

### Part II: Capital Markets Research

| Chapter | Template |
|---------|----------|
| FFJR | [ffjr.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/ffjr.qmd) |
| Ball and Brown (1968) | [bb68.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/bb68.qmd) |
| Beaver (1968) | [beaver68.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/beaver68.qmd) |
| Event studies | [event-studies.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/event-studies.qmd) |
| Post-earnings announcement drift | [pead.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/pead.qmd) |
| Accruals | [accruals.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/accruals.qmd) |
| Earnings management | [earnings-mgt.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/earnings-mgt.qmd) |

### Part III: Causal Inference

| Chapter | Template |
|---------|----------|
| Natural experiments | [natural.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/natural.qmd) |
| Causal mechanisms | [mechanisms.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/mechanisms.qmd) |
| Natural experiments revisited | [natural-revisited.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/natural-revisited.qmd) |
| Instrumental variables | [iv.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/iv.qmd) |
| Panel data | [panel-data.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/panel-data.qmd) |
| Regression discontinuity designs | [rdd.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/rdd.qmd) |

### Part IV: Additional Topics

| Chapter | Template |
|---------|----------|
| Beyond OLS | [glms.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/glms.qmd) |
| Extreme values and sensitivity analysis | [extreme-vals.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/extreme-vals.qmd) |
| Matching | [psm.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/psm.qmd) |
| Prediction | [prediction.qmd](https://raw.githubusercontent.com/iangow/era_pl_templates/main/prediction.qmd) |

</details>

## For instructors

To point a class directly to a chapter, select it in the online guide and copy the address from your browser.
For example, [Chapter 14](https://iangow.github.io/era_pl_templates/?chapter=pead) selects `pead.qmd` and shows the data instructions for that chapter.

Specify the section as well as the question numbers, since numbering restarts in some chapters.
Tell students which files to submit, for example, "Before class, submit `pead.pdf` and `pead.qmd` for Fiscal years, Questions 1–4."
To reproduce a submission, put a copy of the student's `.qmd` file in a separate copy of the templates folder configured to use your data.
Review the code before running it.

## R edition

The [R edition](https://iangow.github.io/far_book/) has its own [templates and setup instructions](https://iangow.github.io/far_templates/).
