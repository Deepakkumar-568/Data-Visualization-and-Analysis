
import pandas as pd

# Read CSV and Excel files
csv_data = pd.read_csv("students.csv")
excel_data = pd.read_excel("students.xlsx")

# Function to calculate measures of dispersion
def calculate_dispersion(df, file_name):

    print("\n", file_name)

    # Calculate Variance
    print("\nVariance:")
    print(df[["Attendance", "CGPA"]].var())

    # Calculate Standard Deviation
    print("\nStandard Deviation:")
    print(df[["Attendance", "CGPA"]].std())


# Calculate dispersion for CSV dataset
calculate_dispersion(csv_data, "CSV Dataset")

# Calculate dispersion for Excel dataset
calculate_dispersion(excel_data, "Excel Dataset")
