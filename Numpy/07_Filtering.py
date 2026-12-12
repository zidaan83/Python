import numpy as np

ages = np.array([[15, 20, 55, 21, 24, 17],
                 [16, 85, 45, 26, 27, 39]])

teenagers = ages[ages < 18]
adults = ages[(ages >= 18) & (ages <= 65)]
teenagers_seniors = ages[(ages < 18) | (ages > 65)]
seniors = ages[ages >= 65]
evens = ages[ages % 2 == 0]
odds = ages[ages % 2 != 0]

print(ages)
print(teenagers)
print(adults)
print(teenagers_seniors)
print(seniors)
print(evens)
print(odds)

adlts = np.where(ages >= 18, ages, 0)
print(adlts)
