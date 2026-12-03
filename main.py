
import subprocess
import sys

print("=" * 45)
print(" STUDENT PERFORMANCE PREDICTION SYSTEM")
print("=" * 45)

print("\n1. Data Preprocessing")
print("2. Data Analysis")
print("3. Data Visualization")
print("4. Train Machine Learning Model")
print("5. Predict Student Performance")
print("6. Exit")

while True:

    choice = input("\nEnter your choice (1-6): ")

    if choice == "1":
        subprocess.run([
            sys.executable,
            "src/data_preprocessing.py"
        ], check=True)

    elif choice == "2":
        subprocess.run([
            sys.executable,
            "src/data_analysis.py"
        ], check=True)

    elif choice == "3":
        subprocess.run([
            sys.executable,
            "src/visualization.py"
        ], check=True)

    elif choice == "4":
        subprocess.run([
            sys.executable,
            "src/train_model.py"
        ], check=True)

    elif choice == "5":
        subprocess.run([
            sys.executable,
            "src/prediction.py"
        ], check=True)

    elif choice == "6":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice! Please try again.")
