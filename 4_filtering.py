import pandas as pd
# filtering = keeping the rows that satisfy a condition
df = pd.read_csv("data.csv")



tall_pokemon = df[df['Height'] >= 2]
print(tall_pokemon)

heavy_pokemon = df[df['Weight'] > 100]
print(heavy_pokemon)