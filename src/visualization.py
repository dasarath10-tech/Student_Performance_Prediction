
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
data = pd.read_csv("dataset/cleaned_student_data.csv")

# Graph 1: Study Hours vs Final Marks
plt.figure(figsize=(8, 5))
plt.scatter(data["study_hours"], data["final_marks"])

plt.title("Study Hours vs Final Marks")
plt.xlabel("Study Hours")
plt.ylabel("Final Marks")
plt.grid(True)

plt.savefig("outputs/study_hours_graph.png")
plt.close()

# Graph 2: Attendance vs Final Marks
plt.figure(figsize=(8, 5))
plt.scatter(data["attendance"], data["final_marks"])

plt.title("Attendance vs Final Marks")
plt.xlabel("Attendance (%)")
plt.ylabel("Final Marks")
plt.grid(True)

plt.savefig("outputs/attendance_graph.png")
plt.close()

print("Graphs created successfully!")
