
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error, r2_score

# Load dataset
data = pd.read_csv("students.csv")

# Select input and output variables
X = data[["Attendance"]]
y = data["CGPA"]

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create Linear Regression model
model = LinearRegression()

# Train the model
model.fit(X_train, y_train)

# Predict CGPA
y_pred = model.predict(X_test)

# Display model coefficients
print("Intercept:", model.intercept_)
print("Coefficient:", model.coef_[0])

# Display actual and predicted values
print("\nActual CGPA:", list(y_test))
print("Predicted CGPA:", y_pred)

# Evaluate the model
print("\nMean Absolute Error:",
      mean_absolute_error(y_test, y_pred))

print("Mean Squared Error:",
      mean_squared_error(y_test, y_pred))

print("R2 Score:", r2_score(y_test, y_pred))

# Predict CGPA for new attendance value
new_attendance = pd.DataFrame({"Attendance": [93]})
predicted_cgpa = model.predict(new_attendance)

print("\nPredicted CGPA for 93% Attendance:",
      predicted_cgpa[0])

# Visualize regression line
plt.figure(figsize=(8, 5))

plt.scatter(X, y, color="blue", label="Actual Data")

plt.plot(
    X,
    model.predict(X),
    color="red",
    label="Regression Line"
)

plt.xlabel("Attendance (%)")
plt.ylabel("CGPA")
plt.title("Linear Regression: Attendance vs CGPA")
plt.legend()
plt.grid(True)

plt.show()

print("\nLinear Regression Model Completed Successfully.")
