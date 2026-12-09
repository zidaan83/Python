# python writng files (.txt, .json, .csv)

# .txt

# Relative path, w
'''
text_data = "I like pizza!"

file_path = "output.txt"

with open(file_path, "w") as file:
    file.write(text_data)
    print(f"txt file '{file_path}' was created")
'''


# Absolute path, w
'''
text_data = "I like pizza!"

file_path = "C:/Users/z/OneDrive/Desktop/output.txt"

with open(file_path, "w") as file:
    file.write(text_data)
    print(f"txt file '{file_path}' was created")
''' 

# Absolute path, x
'''
text_data = "I like pizza!"

file_path = "C:/Users/z/OneDrive/Desktop/output.txt"

try:
    with open(file_path, "x") as file:
        file.write(text_data)
        print(f"txt file '{file_path}' was created")
except FileExistsError:
    print("File already exists")
'''


# lets work with collection
'''
employees = ["sentry", "gambit", "cyclops", "hulk"]

file_path = "C:/Users/z/OneDrive/Desktop/output.txt"

try:
    with open(file_path, "w") as file:
        for employee in employees:
            file.write(employee + " ")
            print(f"txt file '{file_path}' was created")
except FileExistsError:
    print("File already exists")
'''



# .json
'''
import json

employee = {
    "name" : "hulk",
    "age" : 40,
    "job" : "Superhero"
}

file_path = "C:/Users/z/OneDrive/Desktop/output.json"

try:
    with open(file_path, "w") as file:
        json.dump(employee, file)
        print(f"json file '{file_path}' was created")
except FileExistsError:
    print("File already exists")
'''



# .csv

import json
import csv

employees = [["Name", "Age", "Job"],
             ["Hulk", 30, "Superhero"],
             ["Patrick", 20, "unemplyed"],
             ["Zidaan", 18, "Student"]
             ]

file_path = "C:/Users/z/OneDrive/Desktop/output.csv"

try:
    with open(file_path, "w") as file:
        writer = csv.writer(file)
        for row in employees:
            writer.writerow(row)
        print(f"csv file '{file_path}' was created")
except FileExistsError:
    print("File already exists")