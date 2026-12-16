import matplotlib.pyplot as plt
import numpy as np

# Pie chart = circular chart divided into slices to show percentage of the total.
# Good for visualizing distribution among categories

categories = ["Freshmen", "Sophomores", "Juniors", "Seniors"]
values = np.array([300, 250, 275, 225])
colors = ["red", "yellow", "green", "orange"]

plt.pie(values, labels=categories,
        autopct="%1.1f%%",
        colors=colors,
        explode=[0, 0, 0, 0.1],
        shadow=True)

plt.title("Apple Pie")

plt.show()