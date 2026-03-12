import pandas as pd
df = pd.read_csv("data.csv",)
print(df)

# select a column
print(df['Name'])

# selection by rows
print(df.loc[0])