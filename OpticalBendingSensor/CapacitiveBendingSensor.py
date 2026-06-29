# Import
import numpy as np

import EPFLcolors
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter


def signaltonoise(a, axis=0, ddof=0):
    a = np.asanyarray(a)
    m = a.mean(axis)
    sd = a.std(axis=axis, ddof=ddof)
    return np.where(sd == 0, 0, m/sd)


path = r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\Bending_Sensor\CapacitiveBendingSensor.tex"

t1 = []
t2 = []
curv = []
cap = []
first = True

with open(path) as file:
    for line in file:
        words = line.split(" ")
        try:
            if not t1:
                t1.append(float(words[0]))
                curv.append(float(words[1]))
                continue

            if first:
                if float(words[0]) < t1[-1]:
                    first = False
                    t2.append(float(words[0]))
                    cap.append(float(words[1]))
                else:
                    t1.append(float(words[0]))
                    curv.append(float(words[1]))
            else:
                t2.append(float(words[0]))
                cap.append(float(words[1]))
        except:
            pass

cap = np.array(cap)
filt = savgol_filter(cap, 5, 1)

sig1_noise = cap - filt

sig1 = np.mean(filt)

snr1 = (signaltonoise(sig1 + sig1_noise))
print(snr1)


plt.plot(t2, cap)
plt.plot(t2, filt)
plt.plot(t2, sig1 + sig1_noise)
plt.show()

plt.plot(t1, curv)
plt.plot(t2, -0.002701*cap + 0.07537)
plt.show()
