# Import
import EPFLcolors
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import interpolate

l = 50

# reading csv file
df_instron = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Spined Phototransistor Worm\WireStrain\20240709_WireStrainInstron_v2.csv",
                        sep=",")

df_resistance = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Spined Phototransistor Worm\WireStrain\20240709_WireStrainResistance_v2.csv",
                         sep=",")

fig, ax1 = plt.subplots(nrows=1, ncols=1)
ax2 = ax1.twinx()

t1 = np.linspace(0, 1, len(df_instron["Displacement"]))
t2 = np.linspace(-0.09, 1, len(df_resistance["Resistance"]))
t3 = np.linspace(0, 1, len(df_instron["Force"]))
t = np.linspace(0.00, 1, 1000)

f1 = interpolate.interp1d(t1, df_instron["Displacement"]/l)
f2 = interpolate.interp1d(t2, abs(df_resistance["Resistance"]))
f3 = interpolate.interp1d(t3, df_instron["Force"])

ax1.plot(f1(t), f2(t), color=EPFLcolors.colors[0], label="Resistance")
ax2.plot(f1(t), f3(t), color=EPFLcolors.colors[2], label="Force")

ax1.set_xlabel("Strain [-]")
ax1.set_ylabel("Resistance [Ohm]")
ax2.set_ylabel("Force [N]")
ax1.set_yscale('log')
ax1.legend()
plt.show()

#import tikzplotlib
#tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\WireStrainInstron.tex")


