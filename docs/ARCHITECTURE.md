# WalmartCast Architecture

## Data & Model Pipeline

1. **Source Data (`app/Walmart.csv`)**: Weekly store-level sales records across 45 stores with holiday flags and macroeconomic indicators (`Temperature`, `Fuel_Price`, `CPI`, `Unemployment`).
2. **Training & Evaluation (`WalmartCast.ipynb`)**: Performs cleaning, calendar feature extraction (`Year`, `Month`, `WeekOfYear`, `Quarter`), model training, and split comparisons (`Standard`, `Holiday-season`, `Random 80/20`).
3. **Exported Artifacts**:
   - `app/model.joblib`: Serialized scikit-learn prediction pipeline (`Linear Regression`).
   - `app/results.json`: Evaluation metrics, test-split trajectories, and feature importances.

## Streamlit Application (`app/app.py`)

- **Caching**: `load_dataset()` and `load_results_data()` use `@st.cache_data`, while `load_pipeline()` uses `@st.cache_resource` so artifacts load once per session.
- **Tabs**:
  - `Forecast & Simulator`: Interactive scenario forecasting against historical store averages.
  - `Model Benchmark`: Split metrics comparison, actual-vs-predicted trajectories, and feature importance.
  - `Store Insights`: Holiday surge analysis, monthly seasonality, and top-vs-bottom store volume distribution.

