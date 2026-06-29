import os
import numpy as np
import pandas as pd
import cv2
import matplotlib.pyplot as plt
from matplotlib.backends.backend_agg import FigureCanvasAgg as FigureCanvas
from scipy.interpolate import interp1d
from scipy.signal import savgol_filter

import EPFLcolors

plt.style.use('dark_background')

filepath = r"C:\Users\tobia\Uni\Studium\Skripten\Master-Thesis\05 Sensors\Spined Phototransistor Worm\InstronBlobing\SensorData\8Worms_v2.csv"
video_path = filepath[:-4] + ".mp4"

cap = cv2.VideoCapture(video_path)

outvid = cv2.VideoWriter(video_path[:-4] + "_Dynamic_Plot.mp4",
                         cv2.VideoWriter_fourcc(*'mp4v'),
                         30, (640, 480))

# Analysis and Video Creation
df_sensor = pd.read_csv(filepath, sep=",")
df_instron = pd.read_csv(filepath.replace("SensorData", "Instron_EntanglementStrength"), sep=",")

t0 = 0
for time in df_sensor["Time"]:
    if time < t0:
        print(time)
    t0 = time

n_sensors = len(df_sensor.keys())
n_time = len(df_instron["Time"])

for i in range(1, n_sensors):
    data = np.array(df_sensor["Sensor{0:d}".format(i)])

f_force = interp1d(df_instron["Time"], df_instron["Force"])

t_sampling = np.linspace(0, df_instron["Time"][n_time-1], 100)
force = f_force(t_sampling)

corrs = []
start_range = np.linspace(-25, -20, 25)
stop_range = np.linspace(0, 5, 25)

for start in start_range:
    corrs_row = []
    for stop in stop_range:
        t_sensor = np.linspace(start, df_instron["Time"][n_time-1] + stop, len(df_sensor["Time"]))

        corr = 0.0
        for i in range(1, n_sensors, 2):
            f_sensor = interp1d(t_sensor, savgol_filter(df_sensor["Sensor{0:d}".format(i)], 5, 1))
            sensor = f_sensor(t_sampling)
            corr += np.corrcoef(force, sensor)[0, 1]
        corr = corr / n_sensors

        corrs_row.append(corr)
    corrs.append(corrs_row)

corrs = np.array(corrs)
idcs = np.unravel_index(corrs.argmax(), corrs.shape)
start = start_range[idcs[0]]
stop = stop_range[idcs[1]]

print("Corr: {0:.4f}".format(corrs[idcs]))
print("Start: {0:.2f}".format(start))
print("Stop: {0:.2f}".format(stop))

fig = plt.figure(figsize=(12, 6))
gs = fig.add_gridspec(3, 2)
ax0 = fig.add_subplot(gs[:, 0])
ax1 = fig.add_subplot(gs[0, 1])
ax2 = fig.add_subplot(gs[1, 1], sharex=ax1)
ax3 = fig.add_subplot(gs[2, 1], sharex=ax1)
fig.tight_layout()

t_sensor = np.linspace(start, df_instron["Time"][n_time - 1] + stop, len(df_sensor["Time"]))
f_sensor1 = interp1d(t_sensor, df_sensor["Sensor1"]/1e6)
f_sensor3 = interp1d(t_sensor, df_sensor["Sensor3"]/1e6)

force_start = np.argmax(df_instron["Time"] > 0)
sensor_start = np.argmax(t_sensor > 0)

for i in np.arange(0, 120, 1 / 30):
    print("Time: {0:.2f}".format(i))
    cap.set(cv2.CAP_PROP_POS_FRAMES, 60*i)
    ret, frame = cap.read()

    force_end = np.argmax(df_instron["Time"] > i)
    sensor_end = np.argmax(t_sensor > i)

    ax0.cla()
    ax0.axis("off")
    ax1.cla()
    ax2.cla()
    ax3.cla()

    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    frame = frame[500:1400, 300:700]
    ax0.imshow(frame)

    ax1.set_xlabel("Time [s]")
    ax1.set_ylabel("Force [N]")
    ax2.set_xlabel("Time [s]")
    ax3.set_xlabel("Time [s]")
    ax1.set_xlim([0, 125])
    ax2.set_xlim([0, 125])
    ax3.set_xlim([0, 125])
    ax1.set_ylim([-0.7, 2.2])
    ax2.set_ylim([0.57, 1.25])
    ax3.set_ylim([0.57, 1.25])

    ax1.plot(df_instron["Time"][force_start:force_end], df_instron["Force"][force_start:force_end], color=EPFLcolors.colors[0])

    ax2.plot(t_sensor[sensor_start:sensor_end], f_sensor1(t_sensor[sensor_start:sensor_end]), color=EPFLcolors.colors[2])
    ax2.set_ylabel("Robot 1 [M$\Omega$]")

    ax3.plot(t_sensor[sensor_start:sensor_end], f_sensor3(t_sensor[sensor_start:sensor_end]), color=EPFLcolors.colors[2])
    ax3.set_ylabel("Robot 2 [M$\Omega$]")

    canvas = FigureCanvas(fig)
    canvas.draw()
    mat = np.array(canvas.renderer._renderer)
    mat = cv2.cvtColor(mat, cv2.COLOR_RGB2BGR)
    outvid.write(mat)

    plt.savefig(r"C:\Users\tobia\Uni\Studium\Skripten\Master-Thesis\05 Sensors\Spined Phototransistor Worm\InstronBlobing\SensorData\Video\Frame_{0:.0f}.png".format(
        i * 30
    ), bbox_inches="tight")
    plt.pause(0.01)

# Release and close figures
cap.release()
outvid.release()
cv2.destroyAllWindows()
plt.close(fig)
