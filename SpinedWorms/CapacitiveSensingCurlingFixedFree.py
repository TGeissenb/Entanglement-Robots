# Import
import EPFLcolors
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter

# reading csv file
df1 = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Curling Sensor\20240406_Worm_Free_Pressure_Ramp_Up_v1.csv",
                 sep=",")
df2 = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Curling Sensor\20240406_Worm_Fixed_Pressure_Ramp_Up_v1.csv",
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

i = 0
for t in df2["Time"]:
    if t < i:
        print(t)
    else:
        i = t

df2["Time"] = df2["Time"].div(1000)
df2["Time"] = df2["Time"] - df2["Time"][0]

df2[" Worm 1"] = savgol_filter(df2[" Worm 1"], 70, 3)


fig, ax1 = plt.subplots()

ax1.plot(df2["Time"], df2[" Worm 1"], color=EPFLcolors.colors[0])
ax1.plot(df1["Time"], df1[" Worm 1"], color=EPFLcolors.colors[2])

#ax1.plot([0, 2, 60, 70], [0, 15, 25, 25], color=EPFLcolors.colors[0])

ax1.set_xlabel("Time [s]")
ax1.set_ylabel("Delay in charging cycle duration compared \n to shortest cycle duration [ms]")

ax1.legend(["Fixed Worm", "Free Worm"], bbox_to_anchor=(0.9, 0.9))

#ax2.set_ylim(ymin=0)

plt.show()

#import tikzplotlib
#tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\CCS_Test_Curl_Worm.tex")
