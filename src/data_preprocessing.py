
import pandas as pd

# Load student dataset
data = pd.read_csv("dataset/student_data.csv")

print("Original Student Dataset:")
print(data)

# Check missing values
print("\nMissing Values:")
print(data.isnull().sum())

# Remove duplicate records
data = data.drop_duplicates()

# Fill missing numerical values with column averages
data = data.fillna(data.mean(numeric_only=True))

# Save cleaned dataset
data.to_csv("dataset/cleaned_student_data.csv", index=False)

print("\nCleaned Dataset:")
print(data)

print("\nData preprocessing completed successfully!")
