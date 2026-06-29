# Import
import numpy as np

import EPFLcolors
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter
from sklearn.linear_model import LinearRegression

# reading csv file
df0 = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Curling Sensor\CylinderRolling3\20240410_Rolling_15_000.csv",
                 sep=",")
df1 = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Curling Sensor\CylinderRolling3\20240410_Rolling_15_010.csv",
                 sep=",")
df2 = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Curling Sensor\CylinderRolling3\20240410_Rolling_15_020.csv",
                 sep=",")
df3 = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Curling Sensor\CylinderRolling3\20240410_Rolling_25_000.csv",
                 sep=",")
df4 = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Curling Sensor\CylinderRolling3\20240410_Rolling_25_010.csv",
                 sep=",")
df5 = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Curling Sensor\CylinderRolling3\20240410_Rolling_25_020.csv",
                 sep=",")
df6 = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Curling Sensor\CylinderRolling3\20240410_Rolling_35_000.csv",
                 sep=",")
df7 = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Curling Sensor\CylinderRolling3\20240410_Rolling_35_010.csv",
                 sep=",")
df8 = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Curling Sensor\CylinderRolling3\20240410_Rolling_35_020.csv",
                 sep=",")
df = [[df0, df1, df2],
      [df3, df4, df5],
      [df6, df7, df8]]

print(df0.head())

fig, ax1 = plt.subplots(nrows=1, ncols=3, sharey=True)

for i, di in enumerate(df):
    for j, dfi in enumerate(di):
        #dfi["Time"] = dfi["Time"].div(1000)
        #dfi["Time"] = dfi["Time"] - dfi["Time"][0]

        dfi[" Worm 1"] = savgol_filter(dfi[" Worm 1"], 7, 3)
        """
        model = LinearRegression()
        x = np.linspace(0, 10, len(dfi[" Worm 1"])).reshape(-1, 1)
        y = np.array(dfi[" Worm 1"]).reshape(-1, 1)
        model.fit(x, y)
        r2_score = model.score(x, y)
        print(f"R-squared value: {r2_score}")
        """

        ax1[j].plot(np.linspace(0, 260, len(dfi[" Worm 1"])), (dfi[" Worm 1"]) * 1e12,
                 color=EPFLcolors.colors[i])
        #ax1.plot(x, model.predict(x) - model.predict(np.array(0).reshape(1, -1)))

ax1[0].set_xlabel("Winding length [mm]")
ax1[0].set_title("Winding angle: 0°", fontsize=10)
ax1[1].set_xlabel("Winding length [mm]")
ax1[1].set_title("Winding angle: 3.2°", fontsize=10)
ax1[2].set_xlabel("Winding length [mm]")
ax1[2].set_title("Winding angle: 6.4°", fontsize=10)
ax1[0].set_ylabel("Capacitance of the worm robot [pF]")

#ax1.set_ylim([3000, 3300])

ax1[2].legend(["Loop diameter: 15mm", "Loop diameter: 25mm", "Loop diameter: 35mm"], bbox_to_anchor=(1.2, 0.9))

plt.show()


fig, ax1 = plt.subplots(nrows=1, ncols=3, sharey=True)

for i, di in enumerate(df):
    for j, dfi in enumerate(di):
        #dfi["Time"] = dfi["Time"].div(1000)
        #dfi["Time"] = dfi["Time"] - dfi["Time"][0]

        dfi[" Worm 1"] = savgol_filter(dfi[" Worm 1"], 7, 3)
        """
        model = LinearRegression()
        x = np.linspace(0, 10, len(dfi[" Worm 1"])).reshape(-1, 1)
        y = np.array(dfi[" Worm 1"]).reshape(-1, 1)
        model.fit(x, y)
        r2_score = model.score(x, y)
        print(f"R-squared value: {r2_score}")
        """

        ax1[i].plot(np.linspace(0, 260, len(dfi[" Worm 1"])), (dfi[" Worm 1"]) * 1e12,
                 color=EPFLcolors.colors[j])
        #ax1.plot(x, model.predict(x) - model.predict(np.array(0).reshape(1, -1)))

ax1[0].set_xlabel("Winding length [mm]")
ax1[0].set_title("Loop diameter: 15mm", fontsize=10)
ax1[1].set_xlabel("Winding length [mm]")
ax1[1].set_title("Loop diameter: 25mm", fontsize=10)
ax1[2].set_xlabel("Winding length [mm]")
ax1[2].set_title("Loop diameter: 35mm", fontsize=10)
ax1[0].set_ylabel("Capacitance of the worm robot [pF]")

#ax1.set_ylim([3000, 3300])

ax1[2].legend(["Winding angle: 0°", "Winding angle: 3.2°", "Winding angle: 6.4°"], bbox_to_anchor=(1.2, 0.9))

plt.show()
