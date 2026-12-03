import pandas as pd
import numpy as np

# Load student dataset
data = pd.read_csv("dataset/student_data.csv")

# Display dataset
print("STUDENT PERFORMANCE DATA")
print(data)

# Calculate average marks
average = np.mean(data["final_marks"])

print("\nAverage Final Marks:", average)
