import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter

import EPFLcolors

path = r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Spined Phototransistor Worm\StepResponse\20240728_StepIntron_100Strain.csv"

df_sensor = pd.read_csv(path, sep=",")

t = np.arange(len(df_sensor["Resistance"])) * 0.5
t = t[::5]
x = np.array([0, 24, 230, 493, 505, 547, 751, 1106, 1126, 1166, 1366, len(df_sensor["Resistance"])]) * 0.5
y = [0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1]

fig, ax1 = plt.subplots(nrows=1, ncols=1)

ax2 = ax1.twinx()

ax1.plot(x, y, color=EPFLcolors.colors[0], label="Strain")
ax2.plot(t, df_sensor["Resistance"][::5] / 1e6, color=EPFLcolors.colors[2], label="Resistance")

ax1.set_xlabel("Time [s]")
ax1.set_ylabel("Strain [-]")
ax2.set_ylabel(r"Resistance [M$\Omega$]")

ax1.legend()

#plt.show()

import tikzplotlib
tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\Phototransistor Spined Worm\StepResponseInstron.tex")
