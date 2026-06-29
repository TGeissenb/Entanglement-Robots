import matplotlib.pyplot as plt
import numpy as np

from matplotlib import patches

from EPFLcolors import colors


fig = plt.figure()
ax = fig.add_subplot(1, 1, 1)

ax.set_xlim([-3, 3])
ax.set_ylim([-1, 1])
ax.axis("equal")
ax.axis("off")

x = np.arange(0, 3, 0.01)
y = 3 * x/x

ax.plot(x, y, c='r')


plt.show()
