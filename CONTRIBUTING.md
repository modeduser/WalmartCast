# Contributing to WalmartCast

## Local Development Setup

1. Create and activate a Python virtual environment.
2. Install pinned dependencies:

```bash
pip install -r requirements.txt
```

3. Verify Python syntax, artifact loading, and launch the Streamlit app:

```bash
python -m py_compile app/app.py
python scripts/verify_artifacts.py
streamlit run app/app.py
```

## Updating Benchmarks

Re-run `WalmartCast.ipynb` whenever model parameters or preprocessing steps change, then export updated `app/model.joblib` and `app/results.json`.

## Style & Reference

- Formatting defaults are defined in `.editorconfig`.
- See `docs/ARCHITECTURE.md` for data flow and Streamlit caching details.

