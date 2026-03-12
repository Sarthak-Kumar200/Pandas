import pandas as pd
data = ["hello", True, 'lulli', 4.34, 5]
series = pd.Series(data, index=['A', 'B', 'C', 'D', 'E'])
print(series.loc['C'])

calories = {'day1': 5004, 'day2': 7282, 'day3': 3244 }
calories_series = pd.Series(calories)
print(calories_series)