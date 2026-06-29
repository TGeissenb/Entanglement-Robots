import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d

import EPFLcolors

########################################################################################################################
# Sensorless
file1 = open(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Spined Phototransistor Worm\StiffnessComparison\Sensorless\log.txt", 'r')
Lines = file1.readlines()
diff = 0.0
diff_n = 0

data = []
for line in Lines:
    vals = []
    line = line.split(",")
    for elem in line[1:]:
        vals.append(float(elem))

    data.append(vals)

# Convert to numpy array
data_arr = np.empty([len(data), len(max(data, key=lambda x: len(x)))])
data_arr[:] = 360
for i, j in enumerate(data):
    data_arr[i][0:len(j)] = j

fig, ax = plt.subplots(nrows=1, ncols=1)
mean = np.nanmean(data_arr, axis=0)
std = np.nanstd(data_arr, axis=0)
ax.plot(np.arange(data_arr.shape[1]) * 7, mean, color=EPFLcolors.colors[0],
        label="Unsensorized (n={0:d})".format(data_arr.shape[0]))
max_val = np.nanmax(data_arr, axis=0)
max_val = [np.max(max_val[0:i+1]) for i in np.arange(data_arr.shape[1])]
min_val = np.nanmin(data_arr, axis=0)
#ax.fill_between(np.arange(data_arr.shape[1]) * 7, min_val, max_val, color=EPFLcolors.colors[1], alpha=0.2)
ax.fill_between(np.arange(data_arr.shape[1]) * 7, mean - std, mean + std, color=EPFLcolors.colors[1], alpha=0.2)

ax.set_xlabel("Pressure [kPa]")
ax.set_ylabel("Bending angle[°]")

for i in range(len(max_val)):
    diff += max_val[i] - min_val[i]
    diff_n += 1

print("Average Deviation: {0:.4f}".format(diff/diff_n))
mean1 = mean

#plt.show()

########################################################################################################################
# Proprioception and Proximity
file1 = open(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Spined Phototransistor Worm\StiffnessComparison\Proprioception&Proximity\log.txt", 'r')
Lines = file1.readlines()

data = []
for line in Lines:
    vals = []
    line = line.split(",")
    for elem in line[1:]:
        vals.append(float(elem))

    data.append(vals)

# Convert to numpy array
data_arr = np.empty([len(data), len(max(data, key=lambda x: len(x)))])
data_arr[:] = np.nan
for i, j in enumerate(data):
    data_arr[i][0:len(j)] = j


for i in np.arange(data_arr.shape[0]):
    for j in np.arange(data_arr.shape[1]):
        if np.isnan(data_arr[i, j]):
            if data_arr[i, j - 1] < 200:
                data_arr[i, j] = 2 * data_arr[i, j-1] - data_arr[i, j-2]
            elif data_arr[i, j - 1] > 200:
                data_arr[i, j] = 210


#fig, ax = plt.subplots(nrows=1, ncols=1)
mean = np.nanmean(data_arr, axis=0)
std = np.nanstd(data_arr, axis=0)
ax.plot(np.arange(data_arr.shape[1]) * 7, mean, color=EPFLcolors.colors[2],
        label="Sensorized (n={0:d})".format(data_arr.shape[0]))
max_val = np.nanmax(data_arr, axis=0)
max_val = [np.max(max_val[0:i+1]) for i in np.arange(data_arr.shape[1])]
min_val = np.nanmin(data_arr, axis=0)
#ax.fill_between(np.arange(data_arr.shape[1]) * 7, min_val, max_val, color=EPFLcolors.colors[3], alpha=0.2)
ax.fill_between(np.arange(data_arr.shape[1]) * 7, mean - std, mean + std, color=EPFLcolors.colors[3], alpha=0.2)

ax.set_xlabel("Pressure [kPa]")
ax.set_ylabel("Bending angle[°]")

mean2 = mean

#plt.show()

########################################################################################################################
# Proprioception only
file1 = open(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Spined Phototransistor Worm\StiffnessComparison\Proprioception\log.txt", 'r')
Lines = file1.readlines()

data = []
for line in Lines:
    vals = []
    line = line.split(",")
    for elem in line[1:]:
        vals.append(float(elem))

    data.append(vals)

# Convert to numpy array
data_arr = np.empty([len(data), len(max(data, key=lambda x: len(x)))])
data_arr[:] = 360
for i, j in enumerate(data):
    data_arr[i][0:len(j)] = j

mean = np.nanmean(data_arr, axis=0)
std = np.nanstd(data_arr, axis=0)
ax.plot(np.arange(data_arr.shape[1]) * 7, mean, color=EPFLcolors.colors[4],
        label="Proprioception (n={0:d})".format(data_arr.shape[0]))
max_val = np.nanmax(data_arr, axis=0)
max_val = [np.max(max_val[0:i+1]) for i in np.arange(data_arr.shape[1])]
min_val = np.nanmin(data_arr, axis=0)
#ax.fill_between(np.arange(data_arr.shape[1]) * 7, min_val, max_val, color=EPFLcolors.colors[4], alpha=0.2)
ax.fill_between(np.arange(data_arr.shape[1]) * 7, mean - std, mean + std, color=EPFLcolors.colors[4], alpha=0.2)

ax.set_xlabel("Pressure [kPa]")
ax.set_ylabel("Bending angle[°]")

ax.set_ylim([-10, 180])

mean3 = mean

plt.legend()

import tikzplotlib
tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\10 Paper\Figures\Figure5 Stiffness\StiffnessComparison.tex")
plt.show()

m1i = interp1d(np.arange(0, len(mean1)), mean1)
m2i = interp1d(np.arange(0, len(mean2)), mean2)
m3i = interp1d(np.arange(0, len(mean3)), mean3)

p1 = 10
d1 = m1i(p1)
while abs(d1-120) > 0.5:
    p1 = p1 - (d1-120) * 0.01
    d1 = m1i(p1)

p2 = 10
d2 = m2i(p2)
while abs(d2-120) > 0.5:
    p2 = p2 - (d2-120) * 0.01
    d2 = m2i(p2)
print(p2/p1)

p3 = 10
d3 = m3i(p3)
while abs(d3-120) > 0.5:
    p3 = p3 - (d3-120) * 0.01
    d3 = m3i(p3)
print(p3/p1)
