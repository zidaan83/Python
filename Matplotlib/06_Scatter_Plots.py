import matplotlib.pyplot as plt
import numpy as np

# Scatter graph = shows the relationship between two variables, Helps to identify a correlation (+, -, None)
# Example: Study hours vs. Test scores

x1 = np.array([1, 5, 7, 7, 8, 5, 8, 8, 3, 7, 7]) 
y1 = np.array([55, 65, 80, 85, 90, 70, 91, 87, 57, 82, 80])

x2 = np.array([1, 2, 2, 3, 4, 5, 6, 7, 8, 8, 9]) 
y2 = np.array([52, 55, 58, 60, 65, 70, 72, 75, 79, 78, 99])

plt.scatter(x1, y1, color="red",
            s=100,
            alpha=0.5,
            label="Class A")

plt.scatter(x2, y2, color="blue",
            s=100,
            alpha=0.5,
            label="Class B")

plt.title("Test Grades")
plt.xlabel("Hours Studied")
plt.ylabel("Grade")

plt.legend()
plt.show()