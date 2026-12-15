import matplotlib.pyplot as plt
import numpy as np

x = np.array([2023, 2024, 2025, 2026])
y1 = np.array([15, 25, 30, 20])
y2 = np.array([17, 23, 25, 12])

line_style = dict(marker = ".",
                  markersize=30,
                  markerfacecolor="red",
                  markeredgecolor="cyan",
                  linestyle = "dashed",
                  linewidth= 3)

plt.plot(x, y1, color="darkgreen", **line_style)
plt.plot(x, y2, color="purple", **line_style)

plt.show()