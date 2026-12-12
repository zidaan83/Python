import numpy as np

rng = np.random.default_rng()

print(rng.integers(1, 7))
print(rng.integers(1, 7, size=(3, 2)))


# floating point
print(np.random.uniform())


# Shuffling Arrays
array = np.array([1, 2, 3, 4, 5])
rng.shuffle(array)
print(array)


# Random choice
fruits = np.array(["apple", "banana", "kiwi", "berry"])
fruit = rng.choice(fruits, size=(3, 3))
print(fruit)