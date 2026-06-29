# Import
import EPFLcolors
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter

# reading csv file
df = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Proximity Sensor\20240310_Test_Worm_Curling_v2.csv",
                 sep=",")

i = 0
for t in df["Time"]:
    if t < i:
        print(t)
    else:
        i = t

df["Time"] = df["Time"].div(1000)
df["Time"] = df["Time"] - df["Time"][0]

df[" Worm 1"] = savgol_filter(df[" Worm 1"], 10, 3)

fig, ax1 = plt.subplots()
ax2 = ax1.twinx()

actuation = []
for t in df["Time"]:
    if t - int(t/30) * 30 < 5:
        actuation.append(0)
    elif t - int(t/30) * 30 < 15:
        actuation.append((t - int(t/30) * 30 - 5) * 20.68)
    elif t - int(t/30) * 30 < 20:
        actuation.append(206.8)
    elif t - int(t/30) * 30 < 30:
        actuation.append(206.8 - (t - int(t/30) * 30 - 20) * 20.68)
    else:
        print("Error")

ax1.plot(df["Time"], actuation, color=EPFLcolors.colors[0])

ax2.plot(df["Time"], df[" Worm 1"], color=EPFLcolors.colors[2])

ax1.set_xlabel("Time [s]")
ax1.set_ylabel("Applied pressure [kPa]")
ax2.set_ylabel("Delay in charging cycle duration compared \n to shortest cycle duration [ms]")

ax1.set_xlim([0, 175])
ax1.legend("Applied pressure", bbox_to_anchor=(1.2, 1))
ax2.legend("Sensor signal", bbox_to_anchor=(1.2, 0.9))

#plt.show()

import tikzplotlib
tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\CPS_Test_Curl_1Worm.tex")
