import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
from sklearn.metrics import mean_squared_error
from sklearn.preprocessing import MinMaxScaler

# Generate synthetic acoustic index data
np.random.seed(42)
dates = pd.date_range(start='2023-01-01', end='2023-12-31', freq='D')
acoustic_index = np.sin(np.linspace(0, 10*np.pi, len(dates))) + np.random.normal(0, 0.1, len(dates))
data = pd.DataFrame({'date': dates, 'acoustic_index': acoustic_index})
data.set_index('date', inplace=True)

# Scale the data
scaler = MinMaxScaler()
data['acoustic_index'] = scaler.fit_transform(data[['acoustic_index']])

# Split data into training and testing sets
train_size = int(len(data) * 0.8)
train, test = data[:train_size], data[train_size:]

# Fit ARIMA model
try:
    model = ARIMA(train['acoustic_index'], order=(5, 1, 0)) # Example order; tune as needed
    model_fit = model.fit()

    # Make predictions
    predictions = model_fit.predict(start=len(train), end=len(data)-1)

    # Inverse transform the predictions
    predictions = scaler.inverse_transform(np.array(predictions).reshape(-1, 1))
    test['acoustic_index'] = scaler.inverse_transform(test[['acoustic_index']])

    # Evaluate the model
    rmse = np.sqrt(mean_squared_error(test['acoustic_index'], predictions))
    print(f'Root Mean Squared Error: {rmse}')

    # Plot the results
    plt.figure(figsize=(12, 6))
    plt.plot(train['acoustic_index'], label='Training Data')
    plt.plot(test['acoustic_index'], label='Actual Data')
    plt.plot(test.index, predictions, label='Predictions')
    plt.xlabel('Date')
    plt.ylabel('Acoustic Index')
    plt.title('Acoustic Index Forecasting')
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

except Exception as e:
    print(f"An error occurred: {e}")
    print("Consider adjusting the ARIMA model order or checking data for stationarity.")