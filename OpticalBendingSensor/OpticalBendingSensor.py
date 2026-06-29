# Import
import numpy as np

import EPFLcolors
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter

# reading csv file
df = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Optical Bending Sensor\20240516_Effect_Ambient_Light.csv",
                 sep=",")

df["Voltage"] = savgol_filter(df["Voltage"], 10, 3)

fig, ax1 = plt.subplots()


ax1.plot(np.arange(0, len(df["Voltage"]), 10), df["Voltage"][::10]/1023 * 5 / 220000 * 1000000, color=EPFLcolors.colors[0])

ax1.plot([0, len(df["Voltage"])], [0.001, 0.001], color=EPFLcolors.colors[2])
ax1.plot([4000, len(df["Voltage"])], [0.06, 0.06], color='k', linestyle='--')
ax1.plot([4000, len(df["Voltage"])], [1.62, 1.62], color='k', linestyle='--')

ax1.annotate("", xy=(4200, 0.001), xytext=(4200, 0.06), arrowprops=dict(arrowstyle="<|-|>", linewidth=1))
ax1.text(4400, 0.2, "Induced current from\nwaveguide light", verticalalignment='center', horizontalalignment='left')
ax1.annotate("", xy=(4250, 0.02), xytext=(4500, 0.13), arrowprops=dict(arrowstyle="-|>", linewidth=1, linestyle='--'))

ax1.annotate("", xy=(4200, 0.06), xytext=(4200, 1.62), arrowprops=dict(arrowstyle="<|-|>", linewidth=1))
ax1.text(4300, 0.84, "Induced current from\nambient light", verticalalignment='center', horizontalalignment='left')

ax1.annotate("", xy=(1400, 0.08), xytext=(1100, 1.62), arrowprops=dict(arrowstyle="-|>", linewidth=1, linestyle='--'))
ax1.text(1300, 0.92, "Ambient light\nswitched off", verticalalignment='center', horizontalalignment='left')
ax1.annotate("", xy=(3750, 0.08), xytext=(3850, 1.62), arrowprops=dict(arrowstyle="<|-", linewidth=1, linestyle='--'))
ax1.text(3750, 0.72, "Ambient light\nswitched on", verticalalignment='center', horizontalalignment='right')

#ax1.set_xlabel("Time")
ax1.set_ylabel("Phototransistor Current [microA]")
ax1.legend(["Phototransistor Current at Lighting Conditions", "Dark Current at 25°C"])

ax1.set_xlim([0, 6300])

plt.show()

#import tikzplotlib
#tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\OpticalBending_AmbientLight.tex")
