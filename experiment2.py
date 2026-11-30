
import pandas as pd

# Read existing CSV and Excel files
csv_data = pd.read_csv("students.csv")
excel_data = pd.read_excel("students.xlsx")


# Function to clean the dataset
def clean_data(df):
    # Remove extra spaces from column names
    df.columns = df.columns.str.strip()

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Remove extra spaces and standardize text values
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()

    # Standardize text columns
    df["Name"] = df["Name"].str.title()
    df["Gender"] = df["Gender"].str.title()
    df["Department"] = df["Department"].str.upper()
    df["Hostel"] = df["Hostel"].str.title()

    return df


# Clean both datasets
cleaned_csv = clean_data(csv_data)
cleaned_excel = clean_data(excel_data)

# Display original CSV data
print("Original CSV Dataset:")
print(csv_data)

# Display cleaned CSV data
print("\nCleaned CSV Dataset:")
print(cleaned_csv)

# Display original Excel data
print("\nOriginal Excel Dataset:")
print(excel_data)

# Display cleaned Excel data
print("\nCleaned Excel Dataset:")
print(cleaned_excel)

# Save cleaned datasets
cleaned_csv.to_csv("cleaned_students.csv", index=False)
cleaned_excel.to_excel("cleaned_students.xlsx", index=False)

print("\nDuplicate and inconsistency handling completed.")
print("Cleaned files saved successfully.")
