# Import
import EPFLcolors
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import savgol_filter


def signaltonoise(a, axis=0, ddof=0):
    a = np.asanyarray(a)
    m = a.mean(axis)
    sd = a.std(axis=axis, ddof=ddof)
    return np.where(sd == 0, 0, m/sd)

# reading csv file
df = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Proximity Sensor\20240322_TwoWorms_Curling_OnOff_MetalPlate_v1.csv",
                 sep=",")

i = 0
for t in df["Time"]:
    if t < i:
        print(t)
    else:
        i = t

df["Time"] = df["Time"].div(1000)
df["Time"] = df["Time"] - df["Time"][0]

#df[" Worm 1"] = savgol_filter(df[" Worm 1"].div(100), 7, 3)
#df[" Worm 2"] = savgol_filter(df[" Worm 2"].div(100), 7, 3)

print(df.head())

fig, ax = plt.subplots()
ax.plot(df["Time"], df[" Worm 1"], color=EPFLcolors.colors[0])
ax.plot(df["Time"], df[" Worm 2"], color=EPFLcolors.colors[2])


ax.set_xlabel("Time [s]")
ax.set_ylabel("Delay in charging cycle duration compared \n to shortest cycle duration [ms]")
#ax.set_xlim([0, 24])

ax.legend(["Worm 1", "Worm 2"], bbox_to_anchor=(1.04, 1))
plt.show()

w1_filt = savgol_filter(df[" Worm 1"].div(100), 100, 1)
w2_filt = savgol_filter(df[" Worm 2"].div(100), 100, 1)

sig1_noise = df[" Worm 1"].div(100) - w1_filt
sig2_noise = df[" Worm 2"].div(100) - w2_filt

sig1_low = np.mean(w1_filt[np.where(w1_filt < np.mean(w1_filt))])
sig1_high = np.mean(w1_filt[np.where(w1_filt > np.mean(w1_filt))])
sig2_low = np.mean(w2_filt[np.where(w2_filt < np.mean(w2_filt))])
sig2_high = np.mean(w2_filt[np.where(w2_filt > np.mean(w2_filt))])

plt.plot(df["Time"], w1_filt)
plt.plot(df["Time"], w2_filt)
plt.plot([0, 100], [sig1_low, sig1_high])
plt.plot([0, 100], [sig2_low, sig2_high])
plt.plot(df["Time"], sig1_high - sig1_low + sig1_noise)
plt.plot(df["Time"], sig2_high - sig2_low + sig2_noise)
plt.show()

snr1 = (signaltonoise(sig1_high - sig1_low + sig1_noise))
snr2 = (signaltonoise(sig2_high - sig2_low + sig2_noise))
print(snr1)
print(snr2)
print(np.mean([snr1, snr2]))

#import tikzplotlib
#tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\CPS_Test_Curl_1Worm.tex")

