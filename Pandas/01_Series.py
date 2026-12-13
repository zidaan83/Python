import pandas as pd

# Series = A Pandas 1-Dimensional labeled array that can hold any data type

# think of it like a single column spreadsheet (1-Dimensional)
 

'''
data = [100, 102, 104]        #dtype: int64
# data = [100.1, 102.2, 104.3]  #dtype: float64
# data = [True, False, False]   #dtype: bool
# data = ["A", "B", "C"]        #dtype: str

series = pd.Series(data, index=["A", "B", "C"])

series.loc["A"] = 200

print(series)
print(series.loc["A"])
print(series.iloc[1])
'''


'''
data = [100, 102, 104, 200, 202]

series = pd.Series(data, index=["A", "B", "C", "D", "E"])

print(series[series >= 200])
print(series[series < 200])
'''


calories = {"Day1": 1700, "Day2": 1800, "Day3": 2250}

series = pd.Series(calories)

series.loc["Day3"] += 500

print(series.loc["Day2"])
print(series)
print(series[series >= 2000])