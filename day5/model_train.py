from sklearn.linear_model import LinearRegression
from train_test import X_train, X_test, y_train, y_test
model = LinearRegression()
model.fit(X_train, y_train)
predictions = model.predict(X_test)
print("Predictions for Test Set:", predictions)
print("Actual Scores:", y_test.values)