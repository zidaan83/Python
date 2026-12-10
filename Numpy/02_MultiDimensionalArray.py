import numpy as np

# 0 Dimension Array
'''
array = np.array('A')

print(array.ndim)
'''


# 1 Dimensional Array
'''
array = np.array(["A", "B", "C"])

print(array.ndim)
'''


# 2 Dimensional Array
'''
array = np.array([["A", "B", "C"],
                  ["D", "E", "F"],
                  ["G", "H", "I"]])

print(array.ndim)
'''


# 3 Dimensional Array
array = np.array([[["A", "B", "C"], ["D", "E", "F"], ["G", "H", "I"]], 
                  [["J", "K", "L"], ["M", "N", "O"], ["P", "Q", "R"]], 
                  [["S", "T", "U"], ["V", "W", "X"], ["Y", "Z", " "]]])

print(array.ndim)
print(array.shape)

# Multidimensional Indexing
print(array[1, 1, 1])

# String Concatation
word = array[0, 0, 0] + array[2, 0, 0] + array[2, 0, 0]

print(word)