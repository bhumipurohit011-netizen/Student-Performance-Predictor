import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score

# Load dataset
df = pd.read_csv("data/students.csv")

# Features and Target
X = df[["StudyHours", "Attendance", "PreviousMarks", "Assignments"]]
y = df["FinalMarks"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train Model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Test Model
predictions = model.predict(X_test)

score = r2_score(y_test, predictions)

print(f"\nModel Accuracy (R² Score): {score:.2f}")

# Save Model
joblib.dump(model, "models/model.pkl")

print("✅ Model Saved Successfully!")