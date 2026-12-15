# Changelog

All notable changes to the WalmartCast project are documented in this file.

## [2026-12-14]
- Added `.editorconfig` for consistent formatting across Python, Markdown, JSON, and TOML files.
- Added `docs/ARCHITECTURE.md` documenting data flow, artifacts, and Streamlit caching.
- Extracted `FEATURE_COLS`, `MONTH_LABELS`, and `SPLIT_COLORS` constants in `app/app.py`.
- Cross-linked architecture, contributing, and changelog docs from `README.md` and `CONTRIBUTING.md`.

## [2026-12-12]
- Expanded `README.md` with dashboard tab overview, dataset schema, and benchmark tables.
- Added docstrings to cached data/model loaders in `app/app.py`.
- Updated `.gitignore`, `.gitattributes`, and `.streamlit/config.toml` theme comments.

## [2026-10-26]
- Redesigned Streamlit dashboard with a light theme and cleaner layout (`app/app.py`, `.streamlit/config.toml`).

## [2026-10-25]
- Restructured repository into a minimal lab format with a single notebook (`WalmartCast.ipynb`) and unified app (`app/app.py`).

## [2026-10-23]
- Initial repository setup with dataset (`app/Walmart.csv`), trained model (`app/model.joblib`), and benchmark results (`app/results.json`).
