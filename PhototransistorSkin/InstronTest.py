# Import
import EPFLcolors
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter
from scipy import interpolate

# reading csv file
df_sensor = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Phototransistor Array\Instron Test\20240603_Tensile_Strain_Test.csv",
                        sep=",")

df_instron = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Phototransistor Array\Instron Test\Sample_20240603_151138_1.csv",
                         sep=",")

fig, ax1 = plt.subplots(nrows=1, ncols=1)
ax2 = ax1.twinx()

f = interpolate.interp1d(df_instron["Time"], df_instron["Displacement"]/127)
time_filter = np.where(df_sensor["Time"]/1000 < np.max(df_instron["Time"]))

res = df_sensor["Time"][time_filter[0]]/1000
tpoints = res.values

ax1.plot(f(df_instron["Time"][::10]), df_instron["Force"][::10], color=EPFLcolors.colors[0])
ax2.plot(f(tpoints[::10]), (df_sensor["Sensor3"][time_filter[0]]).values[::10] * 5/1024,
         color=EPFLcolors.colors[2])

ax1.set_xlabel("Strain [-]")
ax1.set_ylabel("Force [N]")
ax2.set_ylabel("Voltage drop [V]")

ax1.legend(["Force"], bbox_to_anchor=(0.9, 0.3))
ax2.legend(["Voltage Drop"], bbox_to_anchor=(0.9, 0.2))
#plt.show()

import tikzplotlib
tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\Sensor Skin\InstronPlot.tex")
