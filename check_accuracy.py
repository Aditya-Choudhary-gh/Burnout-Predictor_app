import numpy as np
import joblib
from sklearn.metrics import accuracy_score, confusion_matrix

# Load data
X_test = np.load("data/X_test.npy")
y_test = np.load("data/y_test.npy")

# Load model
model = joblib.load("models/logisticregression.pkl")

# Predict
y_pred = model.predict(X_test)

# Compare
print("First 10 Predictions:", y_pred[:10])
print("First 10 Actual:     ", y_test[:10])

# Accuracy
print("\nAccuracy:", accuracy_score(y_test, y_pred))

# Confusion matrix
print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))


# total accuracy we get her is 87% by 174/200 = 0.87 ( diagnols showing correct predictions)