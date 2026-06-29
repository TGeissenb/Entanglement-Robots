import numpy as np
import pandas as pd
import os
import cv2
import json
import matplotlib.pyplot as plt
from matplotlib.backends.backend_agg import FigureCanvasAgg as FigureCanvas
from scipy.interpolate import interp1d

import EPFLcolors
from CurvatureComputation_v2 import bbox

plt.style.use('dark_background')

key_frames = 4
n_box = 5
step = 2
live_monitor = False

paths = [r"C:\Users\tobia\Uni\Skripten\Master-Thesis\10 Paper\Video\Proximity\20240724_Blobing_v5.mp4"]

for video_path in paths:

    c_min_0 = None
    c_max_0 = None

    cap = cv2.VideoCapture(video_path)

    lower_color_bounds = np.array((0, 5, 135), dtype=np.uint8, ndmin=1)
    #lower_color_bounds = np.array((150, 150, 15), dtype=np.uint8, ndmin=1)
    upper_color_bounds = np.array((100, 120, 255), dtype=np.uint8, ndmin=1)

    obstruction = {"time": [],
                   "val": []}

    for i in range(n_box):
        obstruction["val"].append([])

    outvid = cv2.VideoWriter(video_path[:-4] + "_Mask.mp4",
                             cv2.VideoWriter_fourcc(*'mp4v'),
                             30, (int(cap.get(3)), int(cap.get(4))))

    frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    width = int(cap.get(3))
    height = int(cap.get(4))
    i = 0

    while(cap.isOpened()):
        ret, orig_frame = cap.read()

        if i % key_frames != 0:
            i += 1
            continue

        if ret:
            gray = cv2.cvtColor(orig_frame, cv2.COLOR_BGR2GRAY)
            mask = cv2.inRange(orig_frame, lower_color_bounds, upper_color_bounds)

            # Filter out noise from mask
            mask_filtered = cv2.GaussianBlur(mask, (3, 3), 0)
            mask_filtered = cv2.morphologyEx(mask_filtered, cv2.MORPH_CLOSE, np.ones((9, 9), dtype=np.uint8))
            _, mask_filtered = cv2.threshold(mask_filtered, 250, 255, cv2.THRESH_BINARY)

            mask_rgb = cv2.cvtColor(mask_filtered, cv2.COLOR_GRAY2BGR)
            frame = orig_frame & mask_rgb

            # Find bounding box of mask
            rmin, rmax, cmin, cmax = bbox(mask_filtered)
            #if not c_min_0:
            c_min_0 = cmin
            c_max_0 = cmax
            dr = rmax - rmin
            rows = []
            for v_box in range(n_box):
                rows.append([int(rmin + v_box * dr/n_box), int(rmin + (v_box+1) * dr/n_box)])

            for row in rows:
                frame = cv2.rectangle(frame, (c_min_0, row[0]), (c_max_0, row[1]), (0, 0, 255), 3)

            obstruction["time"].append(i/60.0)
            for it in range(n_box):
                obstruction["val"][it].append(mask[rows[it][0]:rows[it][1], c_min_0:c_max_0].sum().item())

            if live_monitor:
                cv2.imshow('newFrame', frame)
            outvid.write(frame)

        else:
            break

        i += 1
        print("Frame {0:d} of {1:d} analyzed. \t {2:.2f}% completed".format(i, frames, i/float(frames) * 100.0))
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Release everything if job is finished
    cap.release()
    outvid.release()
    cv2.destroyAllWindows()

    with open(video_path[:-4] + ".json", 'w') as f:
        json.dump(obstruction, f)

    with open(video_path[:-4] + ".json", 'r') as f:
        obstruction = json.load(f)

    obstruction["val"] = np.array(obstruction["val"])
    obstruction["time"] = np.array(obstruction["time"])

    df = pd.read_csv(video_path[:-4] + ".csv", sep=",")

    fig, axs = plt.subplots(nrows=7, ncols=1, sharex='all', constrained_layout=True)

    # Interpolations
    corrs = []
    for time_offset in range(0, 100, 2):
        corr = 0.0

        t = (df["Time"] - df["Time"][0]) / 1000
        t2 = obstruction["time"] - obstruction["time"][0]

        t = t[t < t2[len(t2) - 1]]
        t = t[time_offset:]

        obs_int = []
        for i in range(n_box):
            obs = obstruction["val"][i, :]/obstruction["val"][i, 0]
            fobs = interp1d(t2, obs)

            obs_int.append(fobs(t))

        sens1 = ((df["Sensor1"] - df["Sensor1"][0]) * 5/1024)[0:len(t)]
        sens2 = ((df["Sensor2"] - df["Sensor2"][0]) * 5/1024)[0:len(t)]
        sens3 = ((df["Sensor3"] - df["Sensor3"][0]) * 5/1024)[0:len(t)]
        sens4 = ((df["Sensor4"] - df["Sensor4"][0]) * 5/1024)[0:len(t)]
        sens5 = ((df["Sensor5"] - df["Sensor5"][0]) * 5/1024)[0:len(t)]
        sens6 = ((df["Sensor6"] - df["Sensor6"][0]) * 5/1024)[0:len(t)]

        # TO DO: Fix for number of boxes
        corr += np.corrcoef(obs_int[4], sens1)[0, 1]
        corr += np.corrcoef(obs_int[3], sens4)[0, 1]
        corr += np.corrcoef(obs_int[1], sens2)[0, 1]

        corrs.append(corr)

    # Show best shift
    idx = max(enumerate(corrs), key=lambda x: x[1])[0]
    print("Start Offset: {0:d}".format(idx))

    t = (df["Time"] - df["Time"][0])/1000
    t2 = obstruction["time"] - obstruction["time"][0]

    t = t[t < t2[len(t2) - 1]]
    t = t[idx:]

    obs_int = []
    for i in range(n_box):
        obs = obstruction["val"][i, :]/obstruction["val"][i, 0]
        fobs = interp1d(t2, obs)

        obs_int.append(fobs(t))

    sens1 = ((df["Sensor1"] - df["Sensor1"][0]) * 5/1024)[0:len(t)]
    sens2 = ((df["Sensor2"] - df["Sensor2"][0]) * 5/1024)[0:len(t)]
    sens3 = ((df["Sensor3"] - df["Sensor3"][0]) * 5/1024)[0:len(t)]
    sens4 = ((df["Sensor4"] - df["Sensor4"][0]) * 5/1024)[0:len(t)]
    sens5 = ((df["Sensor5"] - df["Sensor5"][0]) * 5/1024)[0:len(t)]
    sens6 = ((df["Sensor6"] - df["Sensor6"][0]) * 5/1024)[0:len(t)]

    total_obs = []
    for i in range(n_box):
        total_obs.append((obstruction["val"][i, :] - obstruction["val"][i, 0])/obstruction["val"][i, 0])

    total_obs = np.array(total_obs)

    axs[0].plot(obstruction["time"][::step],
                ((np.sum(obstruction["val"], axis=0) - np.sum(obstruction["val"][:, 0])) / np.sum(obstruction["val"][:, 0]))[::step],
                color=EPFLcolors.colors[0])
    axs[0].set_ylabel("Visibility of sensorized worm")

    ax1 = axs[1].twinx()
    ax1.plot(t[::step], (obs_int[4])[::step], color=EPFLcolors.colors[0], label="Visibility")
    axs[1].plot(t[::step], sens1[::step], color=EPFLcolors.colors[2], label="Sensor")
    axs[1].text(0.97, 0.15, r'$\rho = ${0:.2f}'.format(np.corrcoef(obs_int[4], sens1)[0, 1]),
                horizontalalignment='right', verticalalignment='center', transform=axs[1].transAxes)
    axs[1].set_ylabel("Tip Front [V]")
    ax1.set_ylabel("Visibility")

    ax2 = axs[2].twinx()
    ax2.plot(t[::step], (obs_int[3])[::step], color=EPFLcolors.colors[0])
    axs[2].plot(t[::step], sens4[::step], color=EPFLcolors.colors[2])
    axs[2].text(0.97, 0.15, r'$\rho = ${0:.2f}'.format(np.corrcoef(obs_int[3], sens4)[0, 1]),
                horizontalalignment='right', verticalalignment='center', transform=axs[2].transAxes)
    axs[2].set_ylabel("Mid Front [V]")
    ax2.set_ylabel("Visibility")

    ax3 = axs[3].twinx()
    ax3.plot(t[::step], (obs_int[1])[::step], color=EPFLcolors.colors[0])
    axs[3].plot(t[::step], sens2[::step], color=EPFLcolors.colors[2])
    axs[3].text(0.97, 0.15, r'$\rho = ${0:.2f}'.format(np.corrcoef(obs_int[1], sens2)[0, 1]),
                horizontalalignment='right', verticalalignment='center', transform=axs[3].transAxes)
    axs[3].set_ylabel("Base Front [V]")
    ax3.set_ylabel("Visibility")

    axs[4].plot(t[::step], sens5[::step], label="Tip Rear")
    axs[4].text(0.97, 0.15, r'$\rho = ${0:.2f}'.format(np.corrcoef(obs_int[4], sens5)[0, 1]),
                horizontalalignment='right', verticalalignment='center', transform=axs[4].transAxes)
    axs[4].set_ylabel("Tip Rear [V]")

    axs[5].plot(t[::step], sens3[::step], label="Mid Rear")
    axs[5].text(0.97, 0.15, r'$\rho = ${0:.2f}'.format(np.corrcoef(obs_int[3], sens3)[0, 1]),
                horizontalalignment='right', verticalalignment='center', transform=axs[5].transAxes)
    axs[5].set_ylabel("Mid Rear [V]")

    axs[6].plot(t[::step], sens6[::step], label="Base Rear")
    axs[6].text(0.97, 0.15, r'$\rho = ${0:.2f}'.format(np.corrcoef(obs_int[1], sens6)[0, 1]),
                horizontalalignment='right', verticalalignment='center', transform=axs[6].transAxes)
    axs[6].set_ylabel("Base Rear [V]")

    axs[6].set_xlabel("Time [s]")
    axs[1].legend(["Sensor", "Visibility"])

    lines_labels = [ax.get_legend_handles_labels() for ax in [axs[1], ax1]]

    plt.savefig(video_path[:-4] + ".png")
    import tikzplotlib
    tikzplotlib.save(video_path[:-4] + ".tex")

    plt.pause(1)
    plt.show()

    # Dynamic video
    outvid2 = cv2.VideoWriter(video_path[:-4] + "_DynamicPlot.mp4",
                              cv2.VideoWriter_fourcc(*'mp4v'),
                              120 / key_frames, (640, 480))
    

    fig, axs = plt.subplots(nrows=3, ncols=1, sharex='all')
    lines, labels = [sum(lol, []) for lol in zip(*lines_labels)]
    fig.legend(lines, labels, bbox_to_anchor=(0.9, 0.9))
    ax1 = axs[0].twinx()
    ax2 = axs[1].twinx()
    ax3 = axs[2].twinx()

    print("{0:d} Datapoints found!".format(len(t)))
    for i in range(0, len(t), step):
        axs[0].cla()
        axs[1].cla()
        axs[2].cla()
        ax1.plot(t[:i], (obs_int[1])[:i], color=EPFLcolors.colors[0], label="Visibility")
        axs[0].plot(t[:i], sens2[:i], color=EPFLcolors.colors[2], label="Sensor")
        axs[0].set_ylabel("Base Sensor [V]")
        ax1.set_ylabel("Visibility")

        ax2.plot(t[:i], (obs_int[3])[:i], color=EPFLcolors.colors[0])
        axs[1].plot(t[:i], sens4[:i], color=EPFLcolors.colors[2])
        axs[1].set_ylabel("Mid Front [V]")
        ax2.set_ylabel("Visibility")

        ax3.plot(t[:i], (obs_int[4])[:i], color=EPFLcolors.colors[0])
        axs[2].plot(t[:i], sens1[:i], color=EPFLcolors.colors[2])
        axs[2].set_ylabel("Tip Sensor [V]")
        ax3.set_ylabel("Visibility")

        axs[2].set_xlabel("Time [s]")
        axs[0].set_xlim([t.min(), t.max()])
        axs[0].set_ylim([sens2.min(), sens2.max()])
        axs[1].set_ylim([sens4.min(), sens4.max()])
        axs[2].set_ylim([sens1.min(), sens1.max()])
        ax1.set_xlim([0, 75])
        ax2.set_xlim([0, 75])
        ax3.set_xlim([0, 75])
        ax1.set_ylim([-0.1, 1.1])
        ax2.set_ylim([-0.1, 1.1])
        ax3.set_ylim([-0.1, 1.1])

        fig.subplots_adjust(left=0.15)
        canvas = FigureCanvas(fig)
        canvas.draw()
        mat2 = np.array(canvas.renderer._renderer)
        mat2 = cv2.cvtColor(mat2, cv2.COLOR_RGB2BGR)

        outvid2.write(mat2)
        print("Frame {0:d} created!".format(i))

    outvid2.release()
