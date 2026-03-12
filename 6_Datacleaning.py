import pandas as pd

# data cleaning = fixing bad data in you data set
df = pd.read_csv("data.csv")
# Dropping irrelevant columns
df = df.drop(columns=['Legendary'])

# Handling missing values
df = df.dropna(subset=['Height', "Weight","Type1", "Type2"])
df = df.fillna({'Type2': "None"})

# Fix inconsistent data


print(df.to_string())