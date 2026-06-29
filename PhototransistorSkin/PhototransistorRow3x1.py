# Import
import EPFLcolors
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter

# reading csv file
df = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Phototransistor Array\20240517_Phototransistor_Array_v1.csv",
                 sep=",")

fig, ax1 = plt.subplots(nrows=1, ncols=1)

ax1.plot(range(len(df["Current1"])), df["Current1"] * 5/1024, color=EPFLcolors.colors[0])
ax1.plot(range(len(df["Current2"])), df["Current2"] * 5/1024, color=EPFLcolors.colors[2])
ax1.plot(range(len(df["Current3"])), df["Current3"] * 5/1024, color=EPFLcolors.colors[3])

ax1.set_xlabel("Time [s]")
ax1.set_ylabel("Voltage Drop [V]")

ax1.legend(["Phototransistor 1", "Phototransistor 2", "Phototransistor 3"], bbox_to_anchor=(0.5, 0.5))

plt.show()

#import tikzplotlib
#tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\CPS_Test_Curl_1Worm.tex")
