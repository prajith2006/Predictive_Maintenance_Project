import pandas as pd

# Load dataset
data = pd.read_csv("data/Thales_Group_Manufacturing.csv")

# Check missing values
print(data.isnull().sum())

# Remove missing values
data = data.dropna()

print("\nAfter removing missing values:")
print(data.shape)