import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d
from scipy.signal import savgol_filter

import EPFLcolors

paths = [r"C:\Users\tobia\Uni\Skripten\Master-Thesis\10 Paper\Gripper Instron Test\Paper Test\Instron_EntanglementStrength",
         r"C:\Users\tobia\Uni\Skripten\Master-Thesis\10 Paper\Gripper Instron Test\Paper Test\SensorData"]

# Find file names
instron_files = []
for root, dirs, files in os.walk(paths[0]):
    for file in files:
        if file.endswith(".csv"):
            instron_files.append(os.path.join(root, file))

sensor_files = []
for root, dirs, files in os.walk(paths[1]):
    for file in files:
        if file.endswith(".csv"):
            sensor_files.append(os.path.join(root, file))

resist = []
force = []

instron_files = [instron_files[-1]]
sensor_files = [sensor_files[-1]]

# Load corresponding files
for i in range(len(instron_files)):

    print(instron_files[i])
    print(sensor_files[i])

    instron_data = []
    sensor_data = []

    with open(instron_files[i], 'r') as fi:
        instron_lines = fi.readlines()

    m = len(instron_lines[0].split(",")) - 1

    for k, line in enumerate(instron_lines):

        if k < 2 or k == len(instron_lines) - 1:
            continue
        elif len(line.strip().split(",")) - 1 != m:
            continue
        else:
            line_values = []
            line_values_string = line.strip().split(",")[1:]
            for value in line_values_string:
                line_values.append(value.replace('"', ""))
            instron_data.append(line_values)

    with open(sensor_files[i], 'r') as fj:
        sensor_lines = fj.readlines()

    n = len(sensor_lines[4].split(","))
    print("N = {0:d}".format(n))

    for k, line in enumerate(sensor_lines):
        if k < 3:
            continue
        elif len(line.strip().split(",")) != n:
            print(k)
        else:
            line_values = []
            line_values_string = line.strip().split(",")
            for value in line_values_string:
                line_values.append(value.replace('"', ""))
            sensor_data.append(line_values)

    instron_data = np.array(instron_data).astype(np.float32)
    sensor_data = np.array(sensor_data).astype(np.float32)

    # Compute correlation between instron sensor and Arduino
    corrs = []
    resistance = []
    for j in range(n):
        f = interp1d(np.arange(sensor_data.shape[0]), sensor_data[:, j])
        t = np.linspace(0, sensor_data.shape[0] - 1, instron_data.shape[0])
        corrs.append(np.corrcoef(instron_data[:, 3], f(t))[0, 1])
        resistance.append(f(t))

    corrs = np.array(corrs)

    z = corrs.argmax()
    print("Sensor {0:d}: Correlation = {1:.2f}".format(z, corrs[z]))

    if True:
        start = -38
        stop = 5
        fig, axs = plt.subplots(figsize=(12, 8), nrows=9, ncols=1, sharex='all')
        axs[0].plot(instron_data[:, 0], instron_data[:, 2], color=EPFLcolors.colors[0])
        axs[0].set_ylabel("Force [N]")
        num = 1
        for j in range(1, n, 2):
            axs[num].plot(np.linspace(start, instron_data[-1, 0] + stop, sensor_data.shape[0]), sensor_data[:, j]/1e6,
                          color=EPFLcolors.colors[2])
            axs[num].set_ylabel(r"Robot {0:d} [M$\Omega$]".format(num))
            axs[num].set_ylim([0, 3])
            num = num + 1

        plt.pause(1)

        axs[-1].set_xlabel("Time [s]")

    resist.append(resistance)
    force.append(instron_data[:, 2])

"""
for i in range(len(resist)):
    res = np.array(resist[i])
    res_avg = np.sum(res[1:], axis=0)
    resist[i] = res_avg

fig, ax = plt.subplots(nrows=1, ncols=1)
for i in range(len(resist)):
    ax.scatter(force[i], savgol_filter(resist[i], 50, 1))

ax.set_xlabel("Force [N]")
ax.set_ylabel("Resistance [$\Omega$]")
#ax.set_ylim([0, 2e7])
"""

import tikzplotlib
tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\10 Paper\Figures\Figure6 Gripping\Gripping.tex")

plt.show()
