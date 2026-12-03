from prediction import predict_electricity_usage

monthly_usage = [120, 135, 150, 145, 165]

prediction = predict_electricity_usage(monthly_usage)

print("Next Month Predicted Usage:", prediction, "kWh")