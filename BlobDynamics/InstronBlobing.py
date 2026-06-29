import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d
from scipy.signal import savgol_filter

import EPFLcolors

path = r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Spined Phototransistor Worm\InstronBlobing\SensorData"

filenames = []
for root, dirs, files in os.walk(path):
    for file in files:
        filenames.append(os.path.join(root, file))

filenames = [r"C:\Users\tobia\Uni\Studium\Skripten\Master-Thesis\05 Sensors\Spined Phototransistor Worm\InstronBlobing\SensorData\8Worms_v2.csv"]

for file in filenames:
    print(file)

    df_sensor = pd.read_csv(file, sep=",")
    df_instron = pd.read_csv(file.replace("SensorData", "Instron_EntanglementStrength"), sep=",")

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

    fig, axs = plt.subplots(nrows=3, ncols=1, sharex='all', constrained_layout=True)
    #Fig, Ax = plt.subplots(nrows=1, ncols=1)

    axs[0].plot(df_instron["Time"][::10], df_instron["Force"][::10], color=EPFLcolors.colors[0])
    axs[0].set_ylabel("Force [N]")
    axs[2].set_xlabel("Time [s]")
    axs[2].set_xlabel("Time [s]")
    axs[0].set_xlim([0, 160])
    axs[1].set_xlim([0, 160])
    axs[2].set_xlim([0, 160])
    axs[0].set_ylim([-0.7, 2.2])
    axs[1].set_ylim([0.57, 1.25])
    axs[2].set_ylim([0.57, 1.25])

    step_size = 1

    for k, i in enumerate([1, 3]):
        t_sensor = np.linspace(start, df_instron["Time"][n_time - 1] + stop, len(df_sensor["Time"]))
        f_sensor = interp1d(t_sensor, df_sensor["Sensor{0:d}".format(i)])

        axs[k+1].plot(np.linspace(start, df_instron["Time"][n_time-1] + stop, len(df_sensor["Time"]))[::step_size],
                    df_sensor["Sensor{0:d}".format(i)][::step_size]/1e6, color=EPFLcolors.colors[2])
        #axs[i].plot(t_sampling, f_sensor(t_sampling)/1000000, color=EPFLcolors.colors[2])
        #axs[i].plot((df_sensor["Time"] - df_sensor["Time"][0])/1000, df_sensor["Sensor{0:d}".format(i)])
        axs[k+1].set_ylabel("Robot {0:d} [M$\Omega$]".format(int((i-1)/2+1)))

        Func = interp1d(np.linspace(start, df_instron["Time"][n_time-1] + stop, len(df_sensor["Time"])),
                    df_sensor["Sensor{0:d}".format(i)])
        #Ax.scatter(df_instron["Force"], Func(df_instron["Time"]))

    #Ax.set_xlabel("Force [N]")
    #Ax.set_ylabel(r"Resistance [$\Omega$]")

    #import tikzplotlib
    #tikzplotlib.save(r"C:\Users\tobia\Uni\Studium\Skripten\Master-Thesis\10 Paper\Figures\Figure6 Gripping\GripperGrip.tex")

    plt.show()
