# Import
import EPFLcolors
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import savgol_filter


def signaltonoise(a, axis=0, ddof=0):
    a = np.asanyarray(a)
    m = a.mean(axis)
    sd = a.std(axis=axis, ddof=ddof)
    return np.where(sd == 0, 0, m/sd)

# reading csv file
df = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Spined Phototransistor Worm\20240628_LightDetection_v1.csv",
                 sep=",")

fig = plt.figure(constrained_layout=True)
gs = fig.add_gridspec(5, 1)
ax01 = fig.add_subplot(gs[0])
ax02 = fig.add_subplot(gs[1], sharex=ax01)
ax03 = fig.add_subplot(gs[2], sharex=ax01)
ax1 = fig.add_subplot(gs[3:5], sharex=ax01)

ax01.plot([0, 126, 126, 157, 157, 177, 177, 215, 215, 290],
          [0, 0, 1, 1, 0, 0, 1, 1, 0, 0], color=EPFLcolors.colors[0])
ax01.set_ylabel("Sensor 1")

ax02.plot([0, 71, 71, 102, 102, 177, 177, 215, 215, 290],
          [0, 0, 1, 1, 0, 0, 1, 1, 0, 0], color=EPFLcolors.colors[2])
ax02.set_ylabel("Sensor 2")

ax03.plot([0, 25, 25, 47, 47, 250, 250, 277, 277, 290],
          [0, 0, 1, 1, 0, 0, 1, 1, 0, 0], color=EPFLcolors.colors[5])
ax03.set_ylabel("Sensor 3")

df["Sensor1"] = df["Sensor1"][:290]
df["Sensor2"] = df["Sensor2"][:290]
df["Sensor3"] = df["Sensor3"][:290]

ax1.plot(range(len(df["Sensor1"])), (df["Sensor1"] - df["Sensor1"][0]) * 5/1024, color=EPFLcolors.colors[0])
ax1.plot(range(len(df["Sensor2"])), (df["Sensor2"] - df["Sensor2"][0]) * 5/1024, color=EPFLcolors.colors[2])
ax1.plot(range(len(df["Sensor3"])), (df["Sensor3"] - df["Sensor3"][0]) * 5/1024, color=EPFLcolors.colors[5])

ax1.set_xlabel("Time [s]")
ax1.set_ylabel("Voltage Drop\nDifference [V]")

#ax1.legend(["Phototransistor 1", "Phototransistor 2", "Phototransistor 3"])

import tikzplotlib
tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\10 Paper\Figures\Figure2 Entanglement\Phototransistor_Detection.tex")
plt.show()

mean_sig = [0, 0, 0,
            np.mean(df["Sensor4"][387:415]),
            np.mean(df["Sensor5"][387:415]),
            np.mean(df["Sensor6"][437:518])]
ranges = [[126, 157], [71, 102], [25, 47], [490, 518], [437, 465], [387, 415]]
snrs = []
for i in range(6):
    key = "Sensor" + str(i+1)
    df_filt = df[key][ranges[i][0]+3:ranges[i][1]-3]
    snrs.append(signaltonoise(df_filt - mean_sig[i]))

print(snrs)
print(np.mean(snrs))
