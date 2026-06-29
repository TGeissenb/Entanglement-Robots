import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from scipy.signal import savgol_filter

import EPFLcolors

paths = [r"C:\Users\tobia\Uni\Skripten\Master-Thesis\10 Paper\Gripper Recording\No Object",
         r"C:\Users\tobia\Uni\Skripten\Master-Thesis\10 Paper\Gripper Recording\Tennisball"]

results = {}


for path in paths:

    actuation_med = [[], [], [], [], [], [], [], [], [], [], [], [], [], [], [], []]
    reference_med = [[], [], [], [], [], [], [], [], [], [], [], [], [], [], [], []]
    successful = []

    filenames = []
    for root, dirs, files in os.walk(path):
        for file in files:
            filenames.append(os.path.join(root, file))

    for file in filenames:
        print(file)
        if file.endswith("f.csv"):
            successful.append(False)
        else:
            successful.append(True)

        time = []
        sensors = [[], [], [], [], [], [], [], [], [], [], [], [], [], [], [], []]

        with open(file) as file1:
            Lines = file1.readlines()

        for i, line in enumerate(Lines):
            if i < 3:
                continue

            elems = line.split(",")

            if len(time) > 0:
                if float(elems[0]) < time[-1]:
                    print(elems[0])

            time.append(float(elems[0]))
            for k, elem in enumerate(elems[1:]):
                if float(elem) > 1e8:
                    print(float(elem))
                sensors[k].append(float(elem))

        time = np.array(time)
        for k in range(16):
            sensors[k] = np.array(sensors[k])
            sens = sensors[k]
            actuation_med[k].append(np.median(sens[np.where((30000 > time) & (time > 20000))]))
            reference_med[k].append(np.median(sens[np.where((5000 > time) & (time > 0))]))

        """
        fig, axs = plt.subplots(nrows=8, ncols=2, sharex='all', constrained_layout=True)
    
        for i, sensor in enumerate(sensors):
            axs[int(i/2), i % 2].plot(time[0:len(sensor)], sensor)
    
        plt.show()
        """

    actuation_med = np.array(actuation_med)
    reference_med = np.array(reference_med)

    fig, ax = plt.subplots(nrows=1, ncols=1)
    for i in np.arange(actuation_med.shape[1]):
        if successful[i]:
            mark = 'o'
        else:
            mark = '*'
        ax.scatter(np.arange(actuation_med.shape[0]) + 1, actuation_med[:, i], color=EPFLcolors.colors[2], marker=mark)
        ax.scatter(np.arange(actuation_med.shape[0]) + 1, reference_med[:, i], color=EPFLcolors.colors[0], marker=mark)

    ax.set_xlabel("Sensor")
    ax.set_ylabel(r"Resistance [$\Omega$]")
    ax.set_xlim([0, 17])
    ax.legend(["Actuated robots", "Unactuated robots"])
    ax.set_title(os.path.basename(path))

    plt.show()

    # Show only successful grasps
    actuation_med = actuation_med[:, np.where(successful)].squeeze()
    reference_med = reference_med[:, np.where(successful)].squeeze()

    fig, ax = plt.subplots(nrows=1, ncols=1)
    violin = ax.violinplot(actuation_med.T, np.arange(actuation_med.shape[0]) + 1, showextrema=True, showmeans=False, showmedians=True)
    for partname in ('cbars', 'cmins', 'cmaxes', 'cmedians'):
        vp = violin[partname]
        vp.set_edgecolor(EPFLcolors.colors[2])
    for vp in violin['bodies']:
        vp.set_facecolor(EPFLcolors.colors[2])
        vp.set_alpha(0.3)

    violin = ax.violinplot(reference_med.T, np.arange(reference_med.shape[0]) + 1, showextrema=True, showmeans=False, showmedians=True)
    for partname in ('cbars', 'cmins', 'cmaxes', 'cmedians'):
        vp = violin[partname]
        vp.set_edgecolor(EPFLcolors.colors[0])
    for vp in violin['bodies']:
        vp.set_facecolor(EPFLcolors.colors[0])
        vp.set_alpha(0.3)

    ax.set_xlabel("Sensor")
    ax.set_ylabel(r"Resistance [$\Omega$]")
    ax.set_xlim([0, 17])
    labels = [(mpatches.Patch(color=EPFLcolors.colors[2]), "Actuated robots"),
              (mpatches.Patch(color=EPFLcolors.colors[0]), "Unactuated robots")]
    ax.legend(*zip(*labels), loc=2)
    ax.set_title(os.path.basename(path))

    plt.show()

    results[os.path.basename(path)] = actuation_med

# Compare across objects
fig, ax = plt.subplots(nrows=1, ncols=1)
labels = []

for i, key in enumerate(results.keys()):
    violin = ax.violinplot(results[key].T / 1000000, np.arange(results[key].shape[0]) + 1, showextrema=True, showmeans=False,
                           showmedians=True)
    for partname in ('cbars', 'cmins', 'cmaxes', 'cmedians'):
        vp = violin[partname]
        vp.set_edgecolor(EPFLcolors.colors[2*i])
    for vp in violin['bodies']:
        vp.set_facecolor(EPFLcolors.colors[2*i])
        vp.set_alpha(0.3)

    labels.append((mpatches.Patch(color=EPFLcolors.colors[2*i]), key))

ax.set_xlabel("Sensor")
ax.set_ylabel(r"Resistance [$M\Omega$]")
ax.set_xlim([0, 17])
ax.legend(*zip(*labels), loc=2)

import tikzplotlib
tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\Gripper_Objects.tex")

plt.show()
