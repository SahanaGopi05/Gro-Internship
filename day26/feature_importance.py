
import joblib
import pandas as pd
import matplotlib.pyplot as plt

# Load the trained XGBoost model
model = joblib.load("models/fraud_xgboost_model.joblib")

# Get feature importance scores
importance = model.feature_importances_

# Get feature names
feature_names = [
    "Time", "V1", "V2", "V3", "V4", "V5",
    "V6", "V7", "V8", "V9", "V10", "V11",
    "V12", "V13", "V14", "V15", "V16", "V17",
    "V18", "V19", "V20", "V21", "V22", "V23",
    "V24", "V25", "V26", "V27", "V28", "Amount"
]

# Create a table
importance_df = pd.DataFrame({
    "Feature": feature_names,
    "Importance": importance
})

# Sort by importance
importance_df = importance_df.sort_values(
    by="Importance", ascending=False
)

print(importance_df.head(10))

# Plot the top 10 features
plt.figure(figsize=(10, 6))
plt.barh(
    importance_df["Feature"].head(10)[::-1],
    importance_df["Importance"].head(10)[::-1]
)

plt.xlabel("Importance Score")
plt.ylabel("Features")
plt.title("Top 10 Important Features - XGBoost Fraud Detection")
plt.tight_layout()

plt.savefig("reports/feature_importance.png")
plt.show()
