# Import
import EPFLcolors
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter

# reading csv file
df = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Curling Sensor\20240406_Worm_Free_Pressure_Ramp_Up_v8.csv",
                 sep=",")

i = 0
for t in df["Time"]:
    if t < i:
        print(t)
    else:
        i = t

df["Time"] = df["Time"].div(1000)
df["Time"] = df["Time"] - df["Time"][0]

df[" Worm 1"] = savgol_filter(df[" Worm 1"], 70, 3)

print(df.head())

fig, ax1 = plt.subplots()
ax2 = ax1.twinx()

ax2.plot(df["Time"][::10], df[" Worm 1"][::10] * 0.02, color=EPFLcolors.colors[2])

ax1.plot([0, 2, 60, 70], [0, 15, 25, 25], color=EPFLcolors.colors[0])

ax1.set_xlabel("Time [s]")
ax2.set_ylabel("Charging cycle duration [ms]")
ax1.set_ylabel("Applied pressure [kPa]")

ax2.legend(["Charging cycle duration"], bbox_to_anchor=(0.9, 1))
ax1.legend(["Applied pressure"], bbox_to_anchor=(0.9, 0.9))

#ax2.set_ylim(ymin=0)

plt.show()

#import tikzplotlib
#tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\CCS_Test_Curl_Worm.tex")
