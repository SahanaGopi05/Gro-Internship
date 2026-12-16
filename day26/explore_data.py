import pandas as pd

# Load the dataset
df = pd.read_csv("data/creditcard.csv")

# Display the first 5 rows
print(df.head())

# Check the number of rows and columns
print("\nDataset Shape:")
print(df.shape)

# Count legitimate and fraudulent transactions
print("\nTransaction Class Distribution:")
print(df["Class"].value_counts())

# Check for missing values
print("\nMissing Values:")
print(df.isnull().sum().sum())

print("\nDataset Information:")
print(df.info())

# Separate input features and target
X = df.drop("Class", axis=1)
y = df["Class"]

print("\nInput Features Shape:", X.shape)
print("Target Shape:", y.shape)

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining Data:", X_train.shape)
print("Testing Data:", X_test.shape)

print("\nFraud Distribution in Training Data:")
print(y_train.value_counts())

print("\nFraud Distribution in Testing Data:")
print(y_test.value_counts())