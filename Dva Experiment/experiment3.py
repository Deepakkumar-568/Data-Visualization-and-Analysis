
import pandas as pd

# Read existing CSV and Excel files
csv_data = pd.read_csv("students.csv")
excel_data = pd.read_excel("students.xlsx")


# Function to transform the dataset
def transform_data(df):

    # Standardize categorical values
    df["Gender"] = df["Gender"].str.strip().str.title()
    df["Department"] = df["Department"].str.strip().str.upper()
    df["Hostel"] = df["Hostel"].str.strip().str.title()

    # Min-Max Normalization
    df["Attendance"] = (
        (df["Attendance"] - df["Attendance"].min()) /
        (df["Attendance"].max() - df["Attendance"].min())
    )

    df["CGPA"] = (
        (df["CGPA"] - df["CGPA"].min()) /
        (df["CGPA"].max() - df["CGPA"].min())
    )

    # Binary Encoding
    df["Gender"] = df["Gender"].map({
        "Female": 0,
        "Male": 1
    })

    df["Hostel"] = df["Hostel"].map({
        "No": 0,
        "Yes": 1
    })

    # One-Hot Encoding for Department
    df = pd.get_dummies(
        df,
        columns=["Department"],
        dtype=int
    )

    return df


# Transform CSV and Excel datasets
transformed_csv = transform_data(csv_data.copy())
transformed_excel = transform_data(excel_data.copy())

# Display transformed CSV dataset
print("Transformed CSV Dataset:")
print(transformed_csv)

# Display transformed Excel dataset
print("\nTransformed Excel Dataset:")
print(transformed_excel)

# Save transformed datasets
transformed_csv.to_csv("transformed_students.csv", index=False)
transformed_excel.to_excel("transformed_students.xlsx", index=False)

print("\nData transformation completed successfully.")
print("Normalized and encoded files saved.")
