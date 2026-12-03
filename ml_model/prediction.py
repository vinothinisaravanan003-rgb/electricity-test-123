
import numpy as np
from sklearn.linear_model import LinearRegression


def predict_electricity_usage(monthly_usage):

    # Convert usage data into NumPy array
    usage = np.array(monthly_usage)

    # Month numbers
    months = np.arange(1, len(usage) + 1).reshape(-1, 1)

    # Create ML model
    model = LinearRegression()

    # Train the model
    model.fit(months, usage)

    # Predict next month
    next_month = np.array([[len(usage) + 1]])

    prediction = model.predict(next_month)

    return round(float(prediction[0]), 2)
