# Import
import EPFLcolors
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter

# reading csv file
df1 = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Curling Sensor\Try1\20240624_Test_for_Report_v1.csv",
                 sep=",")

i = 0
for t in df1["Time"]:
    if t < i:
        print(t)
    else:
        i = t

df1["Time"] = df1["Time"].div(1000)
df1["Time"] = df1["Time"] - df1["Time"][0]

df1[" Worm 1"] = savgol_filter(df1[" Worm 1"], 70, 3)
df1[" Worm 2"] = savgol_filter(df1[" Worm 2"], 70, 3)
df1[" Worm 3"] = savgol_filter(df1[" Worm 3"], 70, 3)
df1[" Worm 4"] = savgol_filter(df1[" Worm 4"], 70, 3)

"""
fig, ax1 = plt.subplots()
ax2 = ax1.twinx()

ax1.plot([0, 20, 40, 52, 72, 74, 94, 96, 116, 120], [0, 0, 140, 140, 0, 0, 140, 140, 0, 0], color=EPFLcolors.colors[0])

ax2.plot(df1["Time"], df1[" Worm 1"] * 0.02, color='blue')
ax2.plot(df1["Time"], df1[" Worm 2"] * 0.02, color='grey', alpha=0.5)
ax2.plot(df1["Time"], df1[" Worm 3"] * 0.02, color='brown')
ax2.plot(df1["Time"], df1[" Worm 4"] * 0.02, color='orange')

#ax1.plot([0, 2, 60, 70], [0, 15, 25, 25], color=EPFLcolors.colors[0])

ax1.set_xlabel("Time [s]")
ax1.set_ylabel("Applied pressure [kPa]")
ax2.set_ylabel("Charging cycle duration [ms]")

ax2.legend(["White Worm", "Yellow Worm", "Red Worm", "Green Worm"], bbox_to_anchor=(0.9, 0.9))

#ax2.set_ylim(ymin=0)

plt.show()
"""
#import tikzplotlib
#tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\CCS_Test_Curl_Blob.tex")


fig, axs = plt.subplots(2, 1, sharex=True)

axs[0].plot([0, 20, 40, 52, 72, 74, 94, 96, 116, 120], [0, 0, 140, 140, 0, 0, 140, 140, 0, 0], color=EPFLcolors.colors[0])

axs[1].plot(df1["Time"], df1[" Worm 1"] * 0.02, color='blue')
axs[1].plot(df1["Time"], df1[" Worm 2"] * 0.02, color='grey', alpha=0.5)
axs[1].plot(df1["Time"], df1[" Worm 3"] * 0.02, color='brown')
axs[1].plot(df1["Time"], df1[" Worm 4"] * 0.02, color='orange')

axs[1].set_xlabel("Time [s]")
axs[0].set_ylabel("Applied pressure [kPa]")
axs[1].set_ylabel("Charging cycle duration [ms]")

axs[1].legend(["White Worm", "Yellow Worm", "Red Worm", "Green Worm"], bbox_to_anchor=(0.9, 0.9))

#plt.show()

import tikzplotlib
tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\CCS_Test_Curl_Blob.tex")
