import pandas as pd 

df = pd.read_csv("data.csv", index_col="Name")

# Selection by column
# print(df["Name"].to_string())
# print(df["Height"].to_string())
# print(df["Weight"].to_string())
# print(df[["Name", "Height", "Weight"]])

# Selection by rows
# print(df.loc["Moltres", ["Type1", "Type2"]])
# print(df.loc["Pikachu"])
# print(df.loc["Charmander":"Blastoise", ["Type1", "Type2"]])
# print(df.iloc[0:11:2, 0:3])


# Exercise
pokemon = input("Enter a Pokemon: ")

try:
    print(df.loc[pokemon])
except KeyError:
    print(f"{pokemon} not found")