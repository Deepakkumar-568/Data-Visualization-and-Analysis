
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.tree import plot_tree
from sklearn.metrics import accuracy_score, classification_report

# Load dataset
data = pd.read_csv("performance.csv")

# Select input and output variables
X = data[["Attendance", "Year"]]
y = data["Performance"]

# Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

# Create Decision Tree model
model = DecisionTreeClassifier(
    criterion="gini",
    max_depth=3,
    random_state=42
)

# Train the model
model.fit(X_train, y_train)

# Predict performance
y_pred = model.predict(X_test)

# Display actual and predicted values
print("Actual Performance:", list(y_test))
print("Predicted Performance:", list(y_pred))

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", accuracy)

# Display classification report
print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))

# Predict for a new student
new_student = pd.DataFrame({
    "Attendance": [93],
    "Year": [2]
})

prediction = model.predict(new_student)

print("\nPredicted Performance for New Student:",
      prediction[0])

# Visualize Decision Tree
plt.figure(figsize=(12, 7))

plot_tree(
    model,
    feature_names=["Attendance", "Year"],
    class_names=model.classes_,
    filled=True,
    rounded=True
)

plt.title("Decision Tree Classification")
plt.show()

print("\nDecision Tree Model Implemented Successfully.")
