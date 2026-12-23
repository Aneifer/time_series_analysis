# Time Series Analysis

Three notebooks that show how to prepare and forecast time series, using simulated data.

Updated: December 2026

| Notebook | Content |
|---|---|
| [Irregular time series](models/irregular_time_series.ipynb) | Converting measurements with varying gaps into a daily series |
| [ARIMA](models/regular_time_series_sales_forecast_arima.ipynb) | Forecasting a single series: monthly sales |
| [VAR](models/multivariate_time_series_temperature_forecast_VAR.ipynb) | Forecasting several series together: temperatures in six cities |

## Result of the VAR model

The model with 8 lags forecasts the last 10 months with an average error (RMSE) of 8.2°C. Repeating the values of the previous year would be off by 8.6°C. The number of lags was chosen on the training data only.

![VAR forecast of the temperatures in six cities](images/var_forecast.png)

## Installation

```bash
git clone https://github.com/Aneifer/time_series_analysis.git
cd time_series_analysis
pip install -r requirements.txt
jupyter lab models
```

`src/data_loader.py` downloads additional exercise data from Kaggle. It needs a Kaggle account and an API token.
