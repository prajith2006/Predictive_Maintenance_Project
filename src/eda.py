import pandas as pd
data = pd.read_csv("data/Thales_Group_Manufacturing.csv")
print(data.head())
print(data.shape)
print(data.columns)
data.info()
print(data.describe())
print(data.isnull().sum())
print(data.duplicated().sum())