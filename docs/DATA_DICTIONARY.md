# WalmartCast Data Dictionary

## Raw Columns (`app/Walmart.csv`)

| Column | Type | Description |
| --- | --- | --- |
| `Store` | int | Store identifier (`1` to `45`) |
| `Date` | date | Week ending date (`DD-MM-YYYY`) |
| `Weekly_Sales` | float | Total weekly store revenue in USD (target) |
| `Holiday_Flag` | int | `1` for major holiday weeks, `0` otherwise |
| `Temperature` | float | Regional average temperature (°F) |
| `Fuel_Price` | float | Regional fuel price (USD/gallon) |
| `CPI` | float | Consumer Price Index |
| `Unemployment` | float | Regional unemployment rate (%) |

## Derived Calendar Features

- `Year`: Calendar year extracted from `Date`
- `Month`: Month number (`1`–`12`)
- `WeekOfYear`: ISO week number (`1`–`53`)
- `Quarter`: Calendar quarter (`1`–`4`)

## Holiday Weeks (`Holiday_Flag = 1`)

Holiday surge indicators cover the four major US retail holiday weeks in the dataset: Super Bowl, Labor Day, Thanksgiving, and Christmas.

