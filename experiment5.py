
import pandas as pd

# Read CSV and Excel files
csv_data = pd.read_csv("students.csv")
excel_data = pd.read_excel("students.xlsx")

# Function to calculate central tendency
def calculate_statistics(df, file_name):

    print("\n", file_name)

    # Calculate Mean
    print("\nMean:")
    print(df[["Attendance", "CGPA"]].mean())

    # Calculate Median
    print("\nMedian:")
    print(df[["Attendance", "CGPA"]].median())

    # Calculate Mode
    print("\nMode:")
    print(df[["Attendance", "CGPA", "Gender",
              "Department", "Hostel"]].mode().iloc[0])


# Calculate statistics for CSV dataset
calculate_statistics(csv_data, "CSV Dataset")

# Calculate statistics for Excel dataset
calculate_statistics(excel_data, "Excel Dataset")
