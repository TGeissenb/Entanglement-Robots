# Import
import EPFLcolors
import pandas as pd
import matplotlib.pyplot as plt

# reading csv file
df = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Proximity Sensor\20230301_Test_Worm_Blob_v6.csv",
                 sep=",")
df["Time"] = df["Time"].div(1000)

df["Time"] = df["Time"] - df["Time"][0]
df = df.set_index('Time')

print(df.head())

ax = df.plot(color=[EPFLcolors.colors[0],
                    EPFLcolors.colors[2],
                    EPFLcolors.colors[3],
                    EPFLcolors.colors[5],
                    EPFLcolors.colors[1]])

#ax.plot([0, 24], [50, 50], '--', color=EPFLcolors.colors[4], lw=2)
#plt.text(23.5, 40, 'Threshold for touch detection', color=EPFLcolors.colors[4], ha='right')

ax.set_xlabel("Time [s]")
ax.set_ylabel("Delay in charging cycle duration compared \n to shortest cycle duration [ms]")
#ax.set_xlim([0, 24])

#ax.legend(bbox_to_anchor=(1.04, 1))
plt.show()

#import tikzplotlib
#tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\CPS_Test_Touch_4Worms.tex")
