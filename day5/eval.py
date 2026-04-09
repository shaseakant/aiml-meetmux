from sklearn.metrics import mean_squared_error, r2_score
from model_train import X_train, X_test, y_train, y_test, predictions
mse = mean_squared_error(y_test, predictions)
r2 = r2_score(y_test, predictions)
print(f"Mean Squared Error: {mse:.2f}")
print(f"R-Squared Score: {r2:.2f}")