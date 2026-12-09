# File Detection

# relative = folder/file.txt
# absolute = C:\Users\z\OneDrive\Desktop\file.txt

import os

file_path = "file.txt"
# file_path = "C:/Users/z/OneDrive/Desktop/file.txt"

if os.path.exists(file_path):
    print(f"That location '{file_path}' exists")
else:
    print("That location doesn't exist")