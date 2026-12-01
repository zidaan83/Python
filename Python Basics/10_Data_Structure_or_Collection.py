'''
1. List:
    Ordered, Mutable, Allows Duplicate
    Represented with square brackets "[]"
    Use case: when order matters, when you need to add/remove/update items

2. Set = {}
    unordered and immutable and no duplicate

3. Tuple = ()
    ordered and immutable and allows duplicate

4. Dictionary = {} 
    key value pairs, mutable, no duplicates
    eg. {"India":"New Delhi"}
'''

# List
fruits = ["banana", "apple", "kiwi", "mango"]
print(fruits)
print(fruits[0])
print(fruits[0:2])
print(fruits[::2])
print(fruits[::-1])
print(len(fruits))
print("apple" in fruits)
fruits[1] = "pineapple"
fruits.append("litchi")
fruits.remove("mango")

for fruit in fruits:
    print(fruit)