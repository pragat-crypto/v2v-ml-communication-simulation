import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Load Dataset
print("Loading dataset...")
df = pd.read_csv("dataset.csv")

print("Dataset Shape:", df.shape)
print(df.head())

# Features (Input Variables)
X = df[["distance", "speed", "density", "signal_power"]]

# Target (Output)
y = df["packet_success"]

# Train-Test Split (80% train, 20% test)
print("\nSplitting dataset...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Initialize ML Model (Very strong for this type of data)
print("Training Random Forest Model...")
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Predictions
print("Making predictions...")
y_pred = model.predict(X_test)

# Model Evaluation
accuracy = accuracy_score(y_test, y_pred)
print("\n=== MODEL PERFORMANCE ===")
print("Accuracy:", accuracy)

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# Feature Importance (VERY IMPORTANT for research)
importances = model.feature_importances_
features = X.columns

plt.figure()
plt.bar(features, importances)
plt.xlabel("Features")
plt.ylabel("Importance")
plt.title("Feature Importance in V2V Packet Prediction")
plt.show()

# Calculate PDR (Packet Delivery Ratio)
pdr = df["packet_success"].mean() * 100
print("\nPacket Delivery Ratio (PDR):", pdr, "%")