# Market Sales Time Series Forecasting

This project focuses on forecasting daily product sales using Time Series Analysis techniques. The dataset contains historical daily sales records for a specific product sold in a retail store. The objective is to identify trends, seasonality patterns, and forecast future sales using statistical forecasting models.

## Project Overview

In this project, Exploratory Data Analysis (EDA) was performed to understand sales behavior over time. Trend analysis, rolling statistics, seasonal decomposition, stationarity testing, and autocorrelation analysis were conducted before building forecasting models.

Two forecasting approaches were evaluated:

* ARIMA (AutoRegressive Integrated Moving Average)
* SARIMA (Seasonal AutoRegressive Integrated Moving Average)

The models were compared using Mean Absolute Error (MAE), and the SARIMA model achieved the best forecasting performance.

## Dataset

This project uses the Store Item Demand Forecasting Dataset from Kaggle.

Dataset Link:

https://www.kaggle.com/datasets/dhrubangtalukdar/store-item-demand-forecasting-dataset

Due to repository size considerations, the dataset is not included in this repository. Please download the dataset from Kaggle before running the notebook or application.

## Dataset Features

* Date
* Store ID
* Item ID
* Sales
* Price
* Promotion Information
* Weekday
* Month

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Statsmodels
* Scikit-learn
* Streamlit

## Time Series Analysis Steps

1. Data Preparation
2. Trend Analysis
3. Rolling Mean and Rolling Standard Deviation
4. Seasonal Decomposition
5. ADF (Augmented Dickey-Fuller) Stationarity Test
6. First Order Differencing
7. ACF Analysis
8. PACF Analysis
9. ARIMA Modeling
10. SARIMA Modeling
11. Forecasting
12. Model Comparison

## Model Performance

| Model                  | MAE  |
| ---------------------- | ---- |
| ARIMA(1,1,1)           | 8.44 |
| SARIMA(1,1,1)(1,1,1,7) | 6.44 |

The SARIMA model produced lower forecasting error and was selected as the final model.

## Streamlit Application

The Streamlit application allows users to:

* Load the trained SARIMA model
* Select forecast horizon
* Generate future sales forecasts
* Visualize forecast results
* Display forecast tables

### Live Demo

[Live Demo](https://huggingface.co/spaces/MSK34/market-sales-time-series-forecasting)

Replace the link above with your Hugging Face Space URL after deployment.

## Project Structure

```text
market-sales-time-series-forecasting/

│
├── src/
│   ├── app.py
│   └── sarima_model.pkl
│
├── requirements.txt
├── README.md
│

```

## Notes

Dataset files are not required to be uploaded to GitHub if the trained model file is already included. Keeping the dataset locally is sufficient unless project requirements explicitly request dataset sharing.

## Results

The analysis revealed clear weekly seasonal patterns in product sales. While the ARIMA model captured the general sales level, it struggled to model recurring seasonal behavior. The SARIMA model successfully incorporated weekly seasonality and achieved better forecasting performance, reducing MAE from 8.44 to 6.44.

This project demonstrates how classical Time Series forecasting methods can be used to generate reliable sales predictions from historical retail data.

