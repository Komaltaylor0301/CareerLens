import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

df = pd.read_csv("career_lens_dataset.csv")

features = [
    "Python", "SQL", "Excel", "Statistics", "Communication",
    "Problem_Solving", "Data_Visualization", "Machine_Learning",
    "Web_Development", "Database"
]

X = df[features]
y = df["Recommended_Career"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

model = RandomForestClassifier(
    n_estimators=250,
    max_depth=12,
    min_samples_leaf=2,
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print(f"Testing Accuracy: {accuracy * 100:.2f}%")
print("\nClassification Report:")
print(classification_report(y_test, predictions))

joblib.dump(
    {"model": model, "features": features},
    "model.pkl"
)

print("\nModel saved successfully as model.pkl")
