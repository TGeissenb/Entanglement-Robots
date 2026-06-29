# Import
import EPFLcolors
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter

# reading csv file
df0 = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Curling Sensor\CylinderStatic\20240409_NoCurl.csv",
                 sep=",")
df1 = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Curling Sensor\CylinderStatic\20240409_Curl_15_0.csv",
                 sep=",")
df2 = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Curling Sensor\CylinderStatic\20240409_Curl_15_6.csv",
                 sep=",")
df3 = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Curling Sensor\CylinderStatic\20240409_Curl_15_12.csv",
                 sep=",")
df4 = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Curling Sensor\CylinderStatic\20240409_Curl_25_0.csv",
                 sep=",")
df5 = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Curling Sensor\CylinderStatic\20240409_Curl_25_6.csv",
                 sep=",")
df6 = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Curling Sensor\CylinderStatic\20240409_Curl_25_12.csv",
                 sep=",")
df7 = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Curling Sensor\CylinderStatic\20240409_Curl_35_0.csv",
                 sep=",")
df8 = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Curling Sensor\CylinderStatic\20240409_Curl_35_6.csv",
                 sep=",")
df9 = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Curling Sensor\CylinderStatic\20240409_Curl_35_12.csv",
                 sep=",")

df = [df0, df1, df2, df3, df4, df5, df6, df7, df8, df9]
cylinder_diameter = [0, 15, 15, 15, 25, 25, 25, 35, 35, 35]
worm_distance = [0, 0, 6, 12, 0, 6, 12, 0, 6, 12]

fig = plt.figure()
ax1 = fig.add_subplot(projection='3d')

for i, dfi in enumerate(df):
    dfi["Time"] = dfi["Time"].div(1000)
    dfi["Time"] = dfi["Time"] - dfi["Time"][0]

    #dfi[" Worm 1"] = savgol_filter(dfi[" Worm 1"], 63, 3)

    ax1.scatter(cylinder_diameter[i], worm_distance[i], dfi[" Worm 1"].mean())

ax1.set_xlabel("Cylinder diameter [mm]")
ax1.set_ylabel("Worm loop separation [mm]")
ax1.set_zlabel("Sensor signal [ms]")

ax1.legend(["No curl", "15 0", "15 6", "15 12", "25 0", "25 6", "25 12", "35 0", "35 6", "35 12"], bbox_to_anchor=(1.2, 0.9))

plt.show()
