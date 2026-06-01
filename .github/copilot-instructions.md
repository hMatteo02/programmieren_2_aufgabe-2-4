## Purpose

This file gives AI coding agents the minimal, actionable knowledge to be productive working on this repository: a small Streamlit-based EKG viewer that reads data from the `data/` folder. Focus on the concrete, discoverable patterns below.

**Big Picture**

- **Project type:** single-file Streamlit app used as an interactive EKG viewer. See [main.py](main.py#L1-L20).
- **Entrypoint:** `main.py` (run with `streamlit run main.py`). The UI is implemented directly in this script.
- **Data sources:** `data/person_db.json`, `data/activities/activity.csv`, `data/ekg_data/*.txt` — code reads files with relative paths under `data/`.
- **Packaging / deps:** `pyproject.toml` lists `streamlit>=1.57.0` and Python `>=3.14` as requirements. See [pyproject.toml](pyproject.toml#L1-L20).

**How to run locally (minimal, reproducible)**

- Create a venv and install Streamlit (pyproject lists the required version):

  python -m venv .venv
  source .venv/bin/activate
  pip install "streamlit>=1.57.0"

- Start the app:

  streamlit run main.py

If you prefer to install from `pyproject.toml`, use your normal PEP517 workflow, but the above is the simplest reproducible run command.

**Project-specific patterns & gotchas**

- Files currently include literal Markdown/Markdown-style code fences around Python code (for example in [main.py](main.py#L1-L20) and [read_data.py](read_data.py#L1-L30)). When editing or running code, remove the surrounding triple-backtick fences so the file contains valid Python.
- Data is loaded with relative paths. Always assume the process runs with the repository root as CWD (Streamlit does this when you run `streamlit run main.py`). Use explicit `with open("data/...")` context managers and `encoding="utf-8"` when reading files.
- Variable names and UI labels are in German (e.g., `sbVersuchsperson` in `main.py`). Preserve existing label text when editing UI code unless the user asks for translations.

**Quick examples (copy‑paste safe)**

- Robust JSON loader to replace the current `read_data.py` pattern:

  from pathlib import Path
  import json

  p = Path("data/person_db.json")
  with p.open("r", encoding="utf-8") as f:
      person_data = json.load(f)

- Run/debug a small snippet in the same environment as Streamlit by running the script with `python` or using `streamlit run` and inspecting the sidebar / console logs.

**Files to inspect for context**

- [main.py](main.py#L1-L20) — Streamlit UI and entrypoint.
- [read_data.py](read_data.py#L1-L30) — simple JSON loader; currently written as a raw expression and uses `open()` without a context manager.
- [pyproject.toml](pyproject.toml#L1-L30) — project metadata and declared dependency.
- `data/` — contains `person_db.json`, `activities/activity.csv`, and `ekg_data/*.txt` (EKG data text files). Inspect these when modifying parsing logic.

**When changing code, prefer small, local edits**

- Fix the minimal failing issues first (e.g., remove stray characters, replace `open()` with `with open()`), then run `streamlit run main.py` to validate UI behavior.
- Avoid reorganizing into a package unless requested — current structure is flat scripts.

If any part of the repository's intent or external integration is missing from these notes, tell me which area you'd like expanded (data formats, expected UI flows, or testing guidance) and I'll iterate.
