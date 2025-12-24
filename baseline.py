#import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.datasets import fetch_california_housing

# -----------------------------
# Load data
# -----------------------------
data = fetch_california_housing(as_frame=True)
df = data.frame

RANDOM_SEED = 42

X = df.drop("MedHouseVal", axis=1)
y = df["MedHouseVal"]

# -----------------------------
# Split
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=RANDOM_SEED
)

# -----------------------------
# Train
# -----------------------------
print("Training Random Forest Regressor...")
model = RandomForestRegressor(
    n_estimators=10,
    random_state=RANDOM_SEED
)
model.fit(X_train, y_train)

# -----------------------------
# Evaluate
# -----------------------------
y_pred = model.predict(X_test)

mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("---- Metrics ----")
print(f"MSE: {mse:.4f}")
print(f"R2 Score: {r2:.4f}")
