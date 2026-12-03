
import pandas as pd
import numpy as np

# Load cleaned dataset
data = pd.read_csv("dataset/cleaned_student_data.csv")

print("STUDENT PERFORMANCE ANALYSIS")

# Average marks
print("\nAverage Final Marks:")
print(np.mean(data["final_marks"]))

# Highest marks
print("\nHighest Marks:")
print(data["final_marks"].max())

# Lowest marks
print("\nLowest Marks:")
print(data["final_marks"].min())

# Average study hours
print("\nAverage Study Hours:")
print(data["study_hours"].mean())

# Average attendance
print("\nAverage Attendance:")
print(data["attendance"].mean())
