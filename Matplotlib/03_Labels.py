import matplotlib.pyplot as plt
import numpy as np

x = np.array([2023, 2024, 2025, 2026])
y1 = np.array([15, 25, 30, 20])
y2 = np.array([17, 23, 38, 5])
y3 = np.array([13, 15, 20, 30])

plt.title("Class Size", fontsize=25,
                        family="Times New Roman",
                        fontweight="bold",
                        color="#ff0000")

plt.xlabel("Year", fontsize=20,
                    family="Times New Roman",
                    fontweight="bold",
                    color="#0033ff")

plt.ylabel("Students", fontsize=20,
                    family="Times New Roman",
                    fontweight="bold",
                    color="#0033ff")

plt.tick_params(axis="both",
                colors="#064c02b7")

plt.plot(x, y1)
plt.plot(x, y2)
plt.plot(x, y3) 

plt.xticks(x)

plt.show()