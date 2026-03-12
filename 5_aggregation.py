import pandas as pd
df = pd.read_csv("data.csv")

# aggregation = performing the same operation on a number of things at once

# Whole DataFrame
# print(df.mean(numeric_only=True))
# print(df.sum(numeric_only=True))
# print(df.min(numeric_only=True))
# print(df.max(numeric_only=True))
# print(df.count(numeric_only=True))

# Columbs
# print(df['Height'].mean())
# print(df['Weight'].sum())
# print(df['Height'].min())
# print(df['Weight'].max())
# print(df['Height'].count())