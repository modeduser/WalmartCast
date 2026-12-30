# Deployment Notes

## Local Launch

Run the dashboard from the repository root so relative artifact paths resolve cleanly:

```bash
streamlit run app/app.py
```

## Configuration (`.streamlit/config.toml`)

- Light theme palette with Walmart blue (`#0071DC`) primary accent.
- Headless server mode enabled (`headless = true`).
- Usage stats disabled (`gatherUsageStats = false`).

## Dependencies

All Python packages are pinned in `requirements.txt` for reproducible local and Streamlit Community Cloud builds.
