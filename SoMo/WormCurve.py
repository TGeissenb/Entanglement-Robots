import matplotlib.pyplot as plt
import numpy as np

import EPFLcolors

t = np.linspace(-2, 2, 250)

x = 2 * np.sin(t)
y = 0.3 * t ** 3 - 0.5 * t

# A coordinate frame defined by its origin & unit vectors
origin1 = np.array([-3, -2])
xhat1 = np.array([1.1, 0])
yhat1 = np.array([0, 1.1])

# Plotting 2 unit vectors
plt.arrow(*origin1, *xhat1, head_width=0.05, color='k')
plt.arrow(*origin1, *yhat1, head_width=0.05, color='k')
plt.text(origin1[0] + xhat1[0] + 0.2, origin1[1], "x", horizontalalignment='center',
         verticalalignment='center')
plt.text(origin1[0], origin1[1] + yhat1[1] + 0.3, "y", horizontalalignment='center',
         verticalalignment='center')

size = 0.3
plt.plot([x[0], x[0] - size], [y[0], y[0] - 0.25 * size], color='k')
plt.plot(x[0:20] - 0.5 * size, y[0:20] - 0.125 * size, color='k')
plt.arrow(x[19] - 0.5 * size, y[19] - 0.125 * size, -0.005, 0.05, head_width=0.05, color='k')
plt.text(x[0] - 0.5, y[0] + 0.8, "t", horizontalalignment='center',
         verticalalignment='center')

r = 0.1
theta = np.linspace(0, 2*np.pi, 10)
rx = r * np.cos(theta)
ry = r * np.sin(theta)
for i in range(len(x)):
        plt.fill(x[i] + rx, y[i] + ry, color=EPFLcolors.colors[0])

plt.fill(x[0] + rx, y[0] + ry, color='w')
plt.plot(x[0] + rx, y[0] + ry, color=EPFLcolors.colors[0])

plt.plot(x, y, color=EPFLcolors.colors[2])
plt.axis("equal")
plt.axis("off")
plt.show()

#import tikzplotlib
#tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\Worm_Curve.tex")
