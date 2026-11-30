
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read CSV and Excel datasets
csv_data = pd.read_csv("students.csv")
excel_data = pd.read_excel("students.xlsx")


# Function to perform EDA
def perform_eda(df, file_name):

    print("\n==========", file_name, "==========")

    # Display first five rows
    print("\nFirst Five Rows:")
    print(df.head())

    # Dataset information
    print("\nDataset Information:")
    df.info()

    # Statistical summary
    print("\nStatistical Summary:")
    print(df.describe())

    # Check missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # Check duplicate records
    print("\nDuplicate Records:")
    print(df.duplicated().sum())

    # Analyze categorical data
    print("\nDepartment Count:")
    print(df["Department"].value_counts())

    print("\nGender Count:")
    print(df["Gender"].value_counts())

    # Histogram
    df[["Attendance", "CGPA"]].hist(
        bins=5,
        figsize=(10, 4),
        edgecolor="black"
    )
    plt.suptitle(file_name + " - Histograms")
    plt.tight_layout()
    plt.show()

    # Boxplot
    plt.figure(figsize=(8, 5))
    sns.boxplot(data=df[["Attendance", "CGPA"]])
    plt.title(file_name + " - Boxplot")
    plt.show()

    # Correlation heatmap
    plt.figure(figsize=(7, 5))
    correlation = df[
        ["Year", "Attendance", "CGPA"]
    ].corr()

    sns.heatmap(
        correlation,
        annot=True,
        cmap="coolwarm",
        fmt=".2f"
    )
    plt.title(file_name + " - Correlation Heatmap")
    plt.show()

    # Count plot
    plt.figure(figsize=(7, 4))
    sns.countplot(data=df, x="Department")
    plt.title(file_name + " - Department Count")
    plt.show()


# Perform EDA on both datasets
perform_eda(csv_data, "CSV Dataset")
perform_eda(excel_data, "Excel Dataset")

print("\nExploratory Data Analysis Completed Successfully.")
