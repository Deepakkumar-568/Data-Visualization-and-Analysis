
import pandas as pd
import matplotlib.pyplot as plt

# Read CSV and Excel files
csv_data = pd.read_csv("students.csv")
excel_data = pd.read_excel("students.xlsx")

# Function to visualize data
def visualize_data(df, file_name):

    print("\nVisualizing:", file_name)

    # Select numerical columns
    numerical_data = df[["Attendance", "CGPA"]]

    # Create histograms
    numerical_data.hist(
        bins=5,
        figsize=(10, 4),
        edgecolor="black"
    )

    plt.suptitle(file_name + " - Histograms")
    plt.tight_layout()
    plt.show()

    # Create boxplots
    plt.figure(figsize=(8, 5))

    numerical_data.boxplot(
        column=["Attendance", "CGPA"]
    )

    plt.title(file_name + " - Boxplots")
    plt.ylabel("Values")
    plt.grid(True)
    plt.show()


# Visualize CSV dataset
visualize_data(csv_data, "CSV Dataset")

# Visualize Excel dataset
visualize_data(excel_data, "Excel Dataset")
