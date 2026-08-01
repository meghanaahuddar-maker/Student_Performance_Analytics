import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Load Dataset
df = pd.read_csv("data/student_data.csv")

# Calculate Percentage
df["Percentage"] = (
    df["Mathematics"] +
    df["Science"] +
    df["Social Science"] +
    df["Computer"] +
    df["English"]
) / 5

# Create Grade
def calculate_grade(p):
    if p >= 90:
        return "A+"
    elif p >= 80:
        return "A"
    elif p >= 70:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 50:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

# Features
X = df[
    [
        "Mathematics",
        "Science",
        "Social Science",
        "Computer",
        "English"
    ]
]
y = df["Grade"]

# Encode Labels
encoder = LabelEncoder()
y = encoder.fit_transform(y)

# Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Models
models = {
    "Decision Tree":
    DecisionTreeClassifier(),
    "Random Forest":
    RandomForestClassifier(),
    "Gradient Boosting":
    GradientBoostingClassifier(),
    "Logistic Regression":
    LogisticRegression(max_iter=1000)
}
best_model = None
best_accuracy = 0
print("\nTraining Models...\n")
for name, model in models.items():
    model.fit(X_train, y_train)
    prediction = model.predict(X_test)
    accuracy = accuracy_score(
        y_test,
        prediction
    )
    print(f"{name}: {accuracy:.4f}")
    if accuracy > best_accuracy:
        best_accuracy = accuracy
        best_model = model

# Save Model
joblib.dump(
    best_model,
    "ml/best_model.pkl"
)
joblib.dump(
    encoder,
    "ml/label_encoder.pkl"
)
print("\nModel Saved Successfully!")
print(f"Best Accuracy: {best_accuracy:.4f}")