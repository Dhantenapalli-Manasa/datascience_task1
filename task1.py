# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Improve plot style
sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)

# Load dataset
try:
    df = pd.read_csv("data.csv")
except FileNotFoundError:
    print("Error: data.csv not found in the current directory.")
    exit()

# Show first 5 rows
print("First 5 rows of the dataset:")
print(df.head())

# Show dataset info
print("\nDataset info:")
print(df.info())

# ----------------------------
# Histogram (Continuous Variable Example)
# ----------------------------
if "Age" in df.columns:
    plt.figure()
    sns.histplot(df["Age"].dropna(), bins=15, kde=True, color="skyblue")
    plt.title("Age Distribution")
    plt.xlabel("Age")
    plt.ylabel("Count")
    plt.show()
else:
    print("Column 'Age' not found. Skipping Age histogram.")

# ----------------------------
# Bar Chart (Categorical Variable Example)
# ----------------------------
if "Gender" in df.columns:
    plt.figure()
    sns.countplot(x="Gender", data=df)
    plt.title("Gender Distribution")
    plt.xlabel("Gender")
    plt.ylabel("Count")
    plt.show()
else:
    print("Column 'Gender' not found. Skipping Gender bar chart.")