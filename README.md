# WalmartCast

Demand forecasting for 45 Walmart stores using historical weekly sales, holiday indicators, and macroeconomic factors (Temperature, Fuel Price, CPI, Unemployment).

## Run on Google Colab

1. Open [Google Colab](https://colab.research.google.com).
2. Choose **GitHub** tab and paste the repository URL: `https://github.com/modeduser/WalmartCast`.
3. Open `WalmartCast.ipynb`.
4. Run all cells (`Runtime > Run all`). No extra package installations are required.

## Run the Streamlit App Locally

```bash
# 1. Clone repository
git clone https://github.com/modeduser/WalmartCast.git
cd WalmartCast

# 2. Install dependencies
pip install -r requirements.txt

# 3. Launch interactive app
streamlit run app/app.py
```

## Dashboard Tabs

- **Forecast & Simulator**: Adjust store, date, holiday flag, and macroeconomic sliders to simulate weekly sales.
- **Model Benchmark**: Compare Baseline, Linear Regression, Decision Tree, and Random Forest metrics across evaluation splits.
- **Store Insights**: Explore store-level historical sales trends and seasonal patterns.

## Model Performance (Standard Split)

| Model | MAE | RMSE | R² |
| --- | ---: | ---: | ---: |
| Baseline | 69,232.34 | 102,107.59 | 0.9634 |
| Linear Regression | 69,831.71 | 98,689.20 | 0.9658 |
| Decision Tree | 79,994.81 | 110,601.86 | 0.9570 |
| Random Forest | 65,099.07 | 93,617.30 | 0.9692 |

### Holiday-Season Split

| Model | MAE | RMSE | R² |
| --- | ---: | ---: | ---: |
| Baseline | 175,766.95 | 303,260.95 | 0.7865 |
| Linear Regression | 121,066.38 | 188,501.50 | 0.9175 |
| Decision Tree | 131,903.51 | 223,154.20 | 0.8844 |
| Random Forest | 116,835.45 | 195,151.09 | 0.9116 |

### Random 80/20 Split

| Model | MAE | RMSE | R² |
| --- | ---: | ---: | ---: |
| Baseline | 91,454.44 | 162,329.93 | 0.9182 |
| Linear Regression | 72,203.41 | 113,996.77 | 0.9597 |
| Decision Tree | 76,822.61 | 157,197.43 | 0.9233 |
| Random Forest | 63,301.37 | 130,300.73 | 0.9473 |

## Project Structure

```text
WalmartCast/
  WalmartCast.ipynb    # Complete end-to-end data cleaning, EDA, and model pipeline
  requirements.txt     # Python dependencies
  README.md            # Quick start guide
  CHANGELOG.md         # Project milestone history
  CONTRIBUTING.md      # Local setup and verification guide
  .gitignore           # Ignored files and caches
  .gitattributes       # Line-ending normalization rules
  .editorconfig        # Editor formatting defaults
  .streamlit/
    config.toml        # Streamlit light theme and server configuration
  docs/
    ARCHITECTURE.md    # Pipeline and Streamlit app architecture notes
    DATA_DICTIONARY.md # Dataset columns and derived calendar features
    DEPLOYMENT.md      # Local and Streamlit Community Cloud notes
  scripts/
    verify_artifacts.py # Artifact loading and sample inference check
  app/
    app.py             # Streamlit web application
    Walmart.csv        # Historical dataset
    model.joblib       # Trained production pipeline (Linear Regression)
    results.json       # Model evaluation metrics, test predictions & feature importance
```

## Dataset Features

- `Store`: Store identifier (1–45)
- `Date`: Week ending date (`DD-MM-YYYY`)
- `Weekly_Sales`: Total weekly sales revenue for the store (target variable)
- `Holiday_Flag`: Binary indicator (`1` for major holiday weeks, `0` otherwise)
- `Temperature`: Average regional temperature (°F)
- `Fuel_Price`: Regional fuel price (USD/gallon)
- `CPI`: Consumer Price Index
- `Unemployment`: Regional unemployment rate (%)

## Further Documentation

- [Architecture Overview](docs/ARCHITECTURE.md)
- [Data Dictionary](docs/DATA_DICTIONARY.md)
- [Deployment Notes](docs/DEPLOYMENT.md)
- [Contributing Guide](CONTRIBUTING.md)
- [Changelog](CHANGELOG.md)
