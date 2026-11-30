
import pandas as pd

# Read existing CSV and Excel files
csv_data = pd.read_csv("students.csv")
excel_data = pd.read_excel("students.xlsx")


# Function to handle missing values
def handle_missing_values(df):

    print("\nMissing Values Before Imputation:")
    print(df.isnull().sum())

    # Mean Imputation for Attendance
    df["Attendance"] = df["Attendance"].fillna(
        df["Attendance"].mean()
    )

    # Median Imputation for CGPA
    df["CGPA"] = df["CGPA"].fillna(
        df["CGPA"].median()
    )

    # Mode Imputation for categorical columns
    categorical_columns = ["Gender", "Department", "Hostel"]

    for col in categorical_columns:
        df[col] = df[col].fillna(df[col].mode()[0])

    print("\nMissing Values After Imputation:")
    print(df.isnull().sum())

    return df


# Handle missing values in CSV dataset
cleaned_csv = handle_missing_values(csv_data.copy())

# Handle missing values in Excel dataset
cleaned_excel = handle_missing_values(excel_data.copy())


# Display cleaned datasets
print("\nCleaned CSV Dataset:")
print(cleaned_csv)

print("\nCleaned Excel Dataset:")
print(cleaned_excel)


# Save cleaned datasets
cleaned_csv.to_csv("imputed_students.csv", index=False)
cleaned_excel.to_excel("imputed_students.xlsx", index=False)

print("\nMissing values handled successfully.")
print("Imputed files saved successfully.")
