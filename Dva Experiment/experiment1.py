
import pandas as pd

# Read data from CSV and Excel files
csv_data = pd.read_csv("students.csv")
excel_data = pd.read_excel("students.xlsx")

# Display CSV dataset
print("Dataset collected from CSV file:")
print(csv_data)

# Display Excel dataset
print("\nDataset collected from Excel file:")
print(excel_data)

# Display data types
print("\nData Types:")
print(csv_data.dtypes)

# Classify attributes
attribute_type = {
    "Student_ID": "Nominal",
    "Name": "Nominal",
    "Gender": "Binary",
    "Department": "Nominal",
    "Year": "Ordinal",
    "Attendance": "Numeric",
    "CGPA": "Continuous Numeric",
    "Hostel": "Binary"
}

print("\nAttribute Classification:")
for key, value in attribute_type.items():
    print(f"{key} --> {value}")
