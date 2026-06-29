import os
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.colors import ListedColormap
from scipy.signal import savgol_filter

import EPFLcolors

path = r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Spined Phototransistor Worm\Blobing\v1"

top = mpl.colormaps['gray'].resampled(128)
newcolors = np.vstack((top(np.linspace(1, 0, 128))))
newcmp = ListedColormap(newcolors, name='WB')

filenames = []
for root, dirs, files in os.walk(path):
    for file in files:
        if file.endswith(".csv"):
            filenames.append(os.path.join(root, file))


for file in filenames:

    file1 = open(file, 'r')
    Lines = file1.readlines()

    posx = file.split('_')[-1]
    posx = int(posx[:-6])

    time = []
    sensor1 = []
    sensor2 = []
    sensor3 = []
    sensor4 = []
    sensor5 = []
    sensor6 = []
    for i, line in enumerate(Lines):
        if i < 3:
            continue

        else:
            elems = line.split(",")
            time.append(int(elems[0]))
            sensor1.append(int(elems[1]))
            sensor2.append(int(elems[2]))
            sensor3.append(int(elems[3]))
            sensor4.append(int(elems[4]))
            sensor5.append(int(elems[5]))
            sensor6.append(int(elems[6]))

    if True:
        fig, ax = plt.subplots(nrows=1, ncols=1)
        ax.plot(time, savgol_filter(sensor1, 100, 3), label="Sensor1")
        ax.plot(time, savgol_filter(sensor2, 100, 3), label="Sensor2")
        ax.plot(time, savgol_filter(sensor3, 100, 3), label="Sensor3")
        ax.plot(time, savgol_filter(sensor4, 100, 3), label="Sensor4")
        ax.plot(time, savgol_filter(sensor5, 100, 3), label="Sensor5")
        ax.plot(time, savgol_filter(sensor6, 100, 3), label="Sensor6")
        plt.legend()
        ax.set_title(os.path.basename(file))
        plt.show()

    tlim = 15000
    rng = int(tlim/time[-1] * len(time))
    sensor1_start = np.median(sensor1[0:rng])
    sensor1_end = np.median(sensor1[-rng:-1])
    sensor2_start = np.median(sensor2[0:rng])
    sensor2_end = np.median(sensor2[-rng:-1])
    sensor3_start = np.median(sensor3[0:rng])
    sensor3_end = np.median(sensor3[-rng:-1])
    sensor4_start = np.median(sensor4[0:rng])
    sensor4_end = np.median(sensor4[-rng:-1])
    sensor5_start = np.median(sensor5[0:rng])
    sensor5_end = np.median(sensor5[-rng:-1])
    sensor6_start = np.median(sensor6[0:rng])
    sensor6_end = np.median(sensor6[-rng:-1])

    sensors = np.array([[sensor1_start, sensor2_start, sensor3_start, sensor4_start, sensor5_start, sensor6_start],
                        [sensor1_end, sensor2_end, sensor3_end, sensor4_end, sensor5_end, sensor6_end],
                        [sensor1_start - sensor1_end, sensor2_start - sensor2_end, sensor3_start - sensor3_end,
                         sensor4_start - sensor4_end, sensor5_start - sensor5_end, sensor6_start - sensor6_end]])

    fig, ax = plt.subplots(nrows=1, ncols=1)

    for i, k in enumerate([1, 2, 3, 6, 5, 4]):
        if i < 3:
            col = 0
        else:
            col = 1
        rect = mpatches.Rectangle((i - 3*col, 1-col), 0.9, 0.9,
                                  color=newcmp(sensors[2, i].astype(np.float32) / 1000))
        ax.add_patch(rect)
        if sensors[2, i] / 1000 > 0.75:
            ax.annotate("Sensor {0:d}".format(k), (i - 3*col + 0.45, 1-col + 0.45), color='w', weight='bold',
                        fontsize=6, ha='center', va='center')
        else:
            ax.annotate("Sensor {0:d}".format(k), (i - 3*col + 0.45, 1-col + 0.45), color='k', weight='bold',
                        fontsize=6, ha='center', va='center')

    ax.annotate("Bottom", (-0.25, 0.45), color='k', weight='bold',
                fontsize=6, ha='center', va='center')
    ax.annotate("Top", (-0.25, 1.45), color='k', weight='bold',
                fontsize=6, ha='center', va='center')
    ax.annotate("Base", (0.5, 2), color='k', weight='bold',
                fontsize=6, ha='center', va='center')
    ax.annotate("Tip", (2.5, 2), color='k', weight='bold',
                fontsize=6, ha='center', va='center')

    ax.plot([3 - 3/200 * abs(posx), 3 - 3/200 * abs(posx)], [0, 1.9], color=EPFLcolors.colors[0])
    ax.annotate("Free Length", (3/200 * abs(posx) + np.sign(posx) * 0.3, 0.95), color='r', weight='bold',
                fontsize=6, ha='center', va='center')

    ax.set_xlim([-0.25, 3])
    ax.set_ylim([0, 2.5])
    ax.set_title(os.path.basename(file))
    ax.axis('off')
    plt.show()
