import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

# Create figure and axis
fig, ax = plt.subplots()

# Polygon points
points = [
    (1, 1),
    (4, 1),
    (5, 3),
    (3, 5),
    (1, 4)
]

# Create polygon
poly = Polygon(points, closed=True)

# Add polygon to graph
ax.add_patch(poly)

# Set graph limits
plt.xlim(0, 6)
plt.ylim(0, 6)

# Show grid
plt.grid()

# Display polygon
plt.show()