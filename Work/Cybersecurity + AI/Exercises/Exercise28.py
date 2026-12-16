import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import GradientBoostingRegressor

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)
from sklearn.neural_network import MLPRegressor

# 1. Create dataset

data = {
    "active_users": [
        10, 20, 15, 30, 50, 40, 60, 70, 80, 90,
        100, 120, 110, 150, 130, 160, 180, 200, 220, 250
    ],

    "requests_per_minute": [
        45, 110, 80, 160, 210, 250, 290, 400, 380, 480,
        520, 610, 580, 810, 650, 850, 920, 1100, 1080, 1350
    ],

    "traffic_mb": [
        12, 25, 19, 37, 53, 48, 65, 85, 87, 102,
        113, 138, 125, 169, 145, 184, 204, 235, 246, 289
    ]
}

df = pd.DataFrame(data)

print(df.head())

# 2. Visualize dataset

plt.scatter(df["active_users"], df["traffic_mb"])

plt.xlabel("Active users")
plt.ylabel("Network traffic (MB/min)")
plt.title("Users vs Network Traffic")

plt.show()

# 3. Features and target

X = df.drop(columns=["traffic_mb"])
y = df["traffic_mb"]

# 4. Split dataset

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.25,
    random_state=42
)

# 5. Create model

model = LinearRegression()

# 6. Train model

model.fit(X_train, y_train)

# 7. Make predictions

y_pred = model.predict(X_test)

# 8. Compare actual and predicted values

results = pd.DataFrame({
    "Actual": y_test.values,
    "Predicted": y_pred.round(2)
})

print(results)

# 9. Evaluate model

print("MAE:", mean_absolute_error(y_test, y_pred))
print("MSE:", mean_squared_error(y_test, y_pred))
print("R2:", r2_score(y_test, y_pred))

# 10. Visualize predictions

plt.scatter(y_test, y_pred)

plt.plot(
    [y.min(), y.max()],
    [y.min(), y.max()],
    color="red",
    linestyle="--"
)

plt.xlabel("Actual traffic")
plt.ylabel("Predicted traffic")
plt.title("Actual vs Predicted")

plt.show()

# 11. Predict new network traffic

new_data = pd.DataFrame({
    "active_users": [175],
    "requests_per_minute": [900]
})

prediction = model.predict(new_data)[0]

print(f"Expected traffic: {prediction:.2f} MB/min")

model = GradientBoostingRegressor()

# 6. Train model

model.fit(X_train, y_train)

# 7. Make predictions

y_pred = model.predict(X_test)

# 8. Compare actual and predicted values

results = pd.DataFrame({
    "Actual": y_test.values,
    "Predicted": y_pred.round(2)
})

print(results)

# 9. Evaluate model

print("MAE:", mean_absolute_error(y_test, y_pred))
print("MSE:", mean_squared_error(y_test, y_pred))
print("R2:", r2_score(y_test, y_pred))

# 10. Visualize predictions

plt.scatter(y_test, y_pred)

plt.plot(
    [y.min(), y.max()],
    [y.min(), y.max()],
    color="red",
    linestyle="--"
)

plt.xlabel("Actual traffic")
plt.ylabel("Predicted traffic")
plt.title("Actual vs Predicted")

plt.show()

# 11. Predict new network traffic

new_data = pd.DataFrame({
    "active_users": [175],
    "requests_per_minute": [900]
})

prediction = model.predict(new_data)[0]

print(f"Expected traffic: {prediction:.2f} MB/min")

model = MLPRegressor()

# 6. Train model

model.fit(X_train, y_train)

# 7. Make predictions

y_pred = model.predict(X_test)

# 8. Compare actual and predicted values

results = pd.DataFrame({
    "Actual": y_test.values,
    "Predicted": y_pred.round(2)
})

print(results)

# 9. Evaluate model

print("MAE:", mean_absolute_error(y_test, y_pred))
print("MSE:", mean_squared_error(y_test, y_pred))
print("R2:", r2_score(y_test, y_pred))

# 10. Visualize predictions

plt.scatter(y_test, y_pred)

plt.plot(
    [y.min(), y.max()],
    [y.min(), y.max()],
    color="red",
    linestyle="--"
)

plt.xlabel("Actual traffic")
plt.ylabel("Predicted traffic")
plt.title("Actual vs Predicted")

plt.show()

# 11. Predict new network traffic

new_data = pd.DataFrame({
    "active_users": [175],
    "requests_per_minute": [900]
})

prediction = model.predict(new_data)[0]

print(f"Expected traffic: {prediction:.2f} MB/min")