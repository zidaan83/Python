import pandas as pd 

# DataFrame = A tabular data structure with rows and columns.
# (2-Dimensional),  Similar to an excel spreadsheet

data = {
    "Name": ["Patrick", "Lisban", "Cho"],
    "Work": ["Consultant", "Boss", "Agent"]
}

df = pd.DataFrame(data, index= ["CBI 1","CBI 2", "CBI 3"])

# Add a new column 
df["Age"] = [43, 41, 34]

# Add a new rows
new_rows = pd.DataFrame([{"Name":"Van Pelt", "Age":29, "Work":"Agent"},
                         {"Name":"Rigsby", "Age":30, "Work":"Agent"}],
                         index = ["CBI 4", "CBI 5"])

df = pd.concat([df, new_rows])

print(df)
# print(df.loc["CBI 1"])
# print(df.iloc[2])