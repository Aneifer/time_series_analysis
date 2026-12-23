## Time Series Analysis

### Overview
This repository contains various techniques and approaches for performing time series analysis. It focuses on analyzing and forecasting time-based data, commonly used in fields such as economics, weather prediction, sales forecasting, and more.

### Contents
- Data Simulation: Various notebooks that generate time series data
- Irregular Time Series: Resampling to regular intervals and interpolation
- Modeling: ARIMA for a single series (sales) and VAR for several related series (temperatures in six cities)
- Model Selection: Choosing the VAR lag length with rolling forecasts on the training data, so that the test data stays unseen
- Visualizations: Clear, interactive visualizations using mainly Plotly Express to visualize trends, forecasts, and model results.

The VAR model with 8 lags forecasts the last 10 months with an average error (RMSE) of 8.2°C. Repeating the values of the previous year would be off by 8.6°C.

![VAR forecast of the temperatures in six cities](images/var_forecast.png)


### Installation
Clone the repository:

```bash
git clone https://github.com/Aneifer/time_series_analysis.git
cd time_series_analysis
```

Install the packages and open the notebooks:

```bash
pip install -r requirements.txt
jupyter lab models
```

`src/data_loader.py` downloads additional exercise data from Kaggle. It needs a Kaggle account and an API token.
