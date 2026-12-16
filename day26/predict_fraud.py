
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split

# Load the saved model
model = joblib.load("models/fraud_xgboost_model.joblib")

# Load dataset
df = pd.read_csv("data/creditcard.csv")

# Separate features and actual labels
X = df.drop("Class", axis=1)
y = df["Class"]

# Recreate the same test split used during training
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Select 10 legitimate transactions
legitimate = X_test[y_test == 0].sample(
    n=10, random_state=7
)

# Select 10 fraudulent transactions
fraudulent = X_test[y_test == 1].sample(
    n=10, random_state=7
)

# Combine both samples
sample = pd.concat([legitimate, fraudulent])

# Generate predictions
predictions = model.predict(sample)

# Get probability of fraud
fraud_probabilities = model.predict_proba(sample)[:, 1]

# Create results table
results = pd.DataFrame({
    "Actual Class": y_test.loc[sample.index].values,
    "Predicted Class": predictions,
    "Fraud Probability": fraud_probabilities
})

# Display results
print("\nFraud Detection Results:")
print(results.to_string(index=False))

# Save results
results.to_csv("reports/sample_predictions.csv", index=False)

print("\nPredictions saved successfully!")
