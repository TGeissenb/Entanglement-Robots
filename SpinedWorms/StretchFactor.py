import numpy as np
import matplotlib.pyplot as plt
import EPFLcolors

t = np.linspace(0, 1, 100)
n_waves = 7
l = 7

x = -l * (np.cos(np.pi * n_waves * (t - np.floor(t * n_waves)/n_waves)) - 2 * np.floor(t * n_waves) - 1) / (2 * n_waves)
y = l * (np.sin(np.pi * n_waves * t)) / (2 * n_waves)

print("X = [{0:.2f}, {1:.2f}]".format(np.min(x), np.max(x)))
print("Y = [{0:.2f}, {1:.2f}]".format(np.min(y), np.max(y)))

fig, axs = plt.subplots(nrows=3, ncols=1, sharex='all')

axs[0].plot(x, y, color=EPFLcolors.colors[0], label="No strain")
axs[1].plot(1.3*x, (1-0.3*1.3)*y, color=EPFLcolors.colors[1], label="30% strain")
axs[2].plot(np.pi/2*x, (0)*y, color=EPFLcolors.colors[2], label="Maximum strain")

axs[0].axis("equal")
axs[1].axis("equal")
axs[2].axis("equal")

axs[0].set_ylim([-1, 1])
axs[1].set_ylim([-1, 1])
axs[2].set_ylim([-1, 1])

axs[2].set_xlabel("X")
axs[0].set_ylabel("Y")
axs[1].set_ylabel("Y")
axs[2].set_ylabel("Y")


lines_labels = [ax.get_legend_handles_labels() for ax in fig.axes]
lines, labels = [sum(lol, []) for lol in zip(*lines_labels)]
fig.legend(lines, labels)

#plt.show()

import tikzplotlib
tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\WireStrain.tex")
