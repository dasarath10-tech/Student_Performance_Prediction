
import joblib
import pandas as pd

# Step 1: Load trained model
model = joblib.load("models/student_model.pkl")

print("STUDENT PERFORMANCE PREDICTION")
print("--------------------------------")

# Step 2: Get student details
study_hours = float(input("Enter Study Hours: "))
attendance = float(input("Enter Attendance (%): "))
previous_marks = float(input("Enter Previous Marks: "))

# Step 3: Validate input
if not (0 <= study_hours <= 24):
    raise ValueError("Study hours must be between 0 and 24.")

if not (0 <= attendance <= 100):
    raise ValueError("Attendance must be between 0 and 100.")

if not (0 <= previous_marks <= 100):
    raise ValueError("Previous marks must be between 0 and 100.")

# Step 4: Prepare input data
student = pd.DataFrame({
    "study_hours": [study_hours],
    "attendance": [attendance],
    "previous_marks": [previous_marks]
})

# Step 5: Predict final marks
prediction = model.predict(student)

predicted_marks = max(0, min(100, prediction[0]))

# Step 6: Display result
print("\nSTUDENT PREDICTION RESULT")
print("--------------------------------")
print("Study Hours:", study_hours)
print("Attendance:", attendance)
print("Previous Marks:", previous_marks)

print("Predicted Final Marks:", round(predicted_marks, 2))

if predicted_marks >= 80:
    print("Performance: Excellent")
elif predicted_marks >= 60:
    print("Performance: Good")
elif predicted_marks >= 40:
    print("Performance: Average")
else:
    print("Performance: Needs Improvement")

print("--------------------------------")
print("Prediction Completed Successfully!")
