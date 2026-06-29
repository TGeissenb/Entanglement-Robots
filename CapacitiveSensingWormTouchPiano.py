# Import
import EPFLcolors
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter
import numpy as np

# reading csv file
df = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Proximity Sensor\20230304_Test_Worm_Touch_v3.csv",
                 sep=",")
df["Time"] = df["Time"].div(1000)

df["Time"] = abs(df["Time"] - df["Time"][0])
#df = df.set_index('Time')

print(df.head())

df[" Worm 1"] = savgol_filter(df[" Worm 1"], 7, 3)
df[" Worm 2"] = savgol_filter(df[" Worm 2"], 7, 3)
df[" Worm 3"] = savgol_filter(df[" Worm 3"], 7, 3)
df[" Worm 4"] = savgol_filter(df[" Worm 4"], 7, 3)

ax = df.plot(x="Time", y=[" Worm 1", " Worm 2", " Worm 3", " Worm 4"],
             color=[EPFLcolors.colors[0],
                    EPFLcolors.colors[2],
                    EPFLcolors.colors[3],
                    EPFLcolors.colors[5]])

ax.plot([0, 24], [50, 50], color=EPFLcolors.colors[4], lw=2)
ax.text(23.5, 40, 'Threshold for touch detection', color=EPFLcolors.colors[4], ha='right')

ax.set_xlabel("Time [s]")
ax.set_ylabel("Delay in charging cycle duration compared \n to shortest cycle duration [ms]")
ax.set_xlim([0, 24])

#ax.legend(bbox_to_anchor=(1.04, 1))
plt.show()

#import tikzplotlib
#tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\CPS_Test_Touch_4Worms.tex")

# Waveform plot
fig, axs = plt.subplots(6, 1, sharex=True, gridspec_kw={'height_ratios': [1, 1, 1, 1, 0.5, 5]})
# Remove horizontal space between axes
fig.subplots_adjust(hspace=0.2)

# Plot each graph, and manually set the y tick values

axs[0].plot([x+0.2 for x in [0, 1.68, 1.68, 2.50, 2.50, 4.83, 4.83, 5.67, 5.67, 12.25, 12.25, 16.37, 16.37, 19.37, 19.37, 20.77, 20.77, 24]], [0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0],
            color=EPFLcolors.colors[0])
axs[1].plot([x+0.2 for x in [0, 3.25, 3.25, 4.12, 4.12, 4.87, 4.87, 5.75, 5.75, 11.77, 11.77, 14.53, 14.53, 14.92, 14.92, 16.2, 16.2, 18.2, 18.2, 18.9, 18.9, 21.92, 21.92, 23.27, 23.27, 24]], [0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0],
            color=EPFLcolors.colors[2])
axs[2].plot([x+0.2 for x in [0, 6.42, 6.42, 7.5, 7.5, 8.13, 8.13, 9.42, 9.42, 11.62, 11.62, 14.37, 14.37, 14.97, 14.97, 16.23, 16.23, 19.87, 19.87, 20.82, 20.82, 22.03, 22.03, 23.3, 23.3, 24]], [0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0],
            color=EPFLcolors.colors[3])
axs[3].plot([x+0.2 for x in [0, 10, 10, 10.73, 10.73, 12.12, 12.15, 14.53, 14.53, 14.91, 14.91, 16.33, 16.33, 17.95, 17.95, 18.78, 18.78, 24]], [0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0],
            color=EPFLcolors.colors[5])

fig.text(0.04, 0.75, 'Binary input signal for \n touching the worm', va='center', rotation='vertical')

axs[4].set_visible(False)

axs[5].plot(df["Time"], df[" Worm 1"], color=EPFLcolors.colors[0])
axs[5].plot(df["Time"], df[" Worm 2"], color=EPFLcolors.colors[2])
axs[5].plot(df["Time"], df[" Worm 3"], color=EPFLcolors.colors[3])
axs[5].plot(df["Time"], df[" Worm 4"], color=EPFLcolors.colors[5])

axs[5].plot([0, 24], [50, 50], color=EPFLcolors.colors[4], lw=2)
axs[5].text(23.5, 30, 'Threshold for touch detection', color=EPFLcolors.colors[4], ha='right')

axs[5].set_xlabel("Time [s]")
axs[5].set_ylabel("Charging delay [ms]")
axs[5].set_xlim([0, 24])

axs[5].legend(["Worm 1", "Worm 2", "Worm 3", "Worm 4"], bbox_to_anchor=(1.04, 1))

plt.show()
#plt.savefig("CPS_Test_Touch_4Worms.svg", format="svg", bbox_inches="tight")

#import tikzplotlib
#tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\CPS_Test_Touch_4Worms.tex")
