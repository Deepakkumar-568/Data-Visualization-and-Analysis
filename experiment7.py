
import pandas as pd

# Read CSV and Excel files
csv_data = pd.read_csv("students.csv")
excel_data = pd.read_excel("students.xlsx")

# Function to perform correlation analysis
def correlation_analysis(df, file_name):

    print("\n", file_name)

    # Select numerical columns
    numerical_data = df[["Year", "Attendance", "CGPA"]]

    # Calculate correlation matrix
    correlation_matrix = numerical_data.corr()

    # Display correlation matrix
    print("\nCorrelation Matrix:")
    print(correlation_matrix)

# Perform correlation analysis on CSV
correlation_analysis(csv_data, "CSV Dataset")

# Perform correlation analysis on Excel
correlation_analysis(excel_data, "Excel Dataset")
