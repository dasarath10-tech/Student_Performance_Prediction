
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

# Step 1: Load cleaned dataset
data = pd.read_csv("dataset/cleaned_student_data.csv")

print("Student Dataset Loaded Successfully!")
print(data)

# Step 2: Select input and output columns
X = data[["study_hours", "attendance", "previous_marks"]]

y = data["final_marks"]

# Step 3: Split training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("\nTraining Records:", len(X_train))
print("Testing Records:", len(X_test))

# Step 4: Create Linear Regression model
model = LinearRegression()

# Step 5: Train the model
model.fit(X_train, y_train)

print("\nModel Training Completed Successfully!")

# Step 6: Predict test data
y_pred = model.predict(X_test)

print("\nActual Marks:", list(y_test))
print("Predicted Marks:", y_pred.round(2))

# Step 7: Evaluate the model
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\nMODEL EVALUATION")
print("Mean Absolute Error:", round(mae, 2))
print("Mean Squared Error:", round(mse, 2))
print("R2 Score:", round(r2, 2))

# Step 8: Save trained model
joblib.dump(model, "models/student_model.pkl")

print("\nModel saved successfully!")
