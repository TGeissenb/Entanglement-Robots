# Import
import EPFLcolors
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatch
import numpy as np
from scipy.signal import savgol_filter

def signaltonoise(a, axis=0, ddof=0):
    a = np.asanyarray(a)
    m = a.mean(axis)
    sd = a.std(axis=axis, ddof=ddof)
    return np.where(sd == 0, 0, m/sd)

# reading csv file
df = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Proximity Sensor\20240310_Test_Worm_Touch_Objects_v2.csv",
                 sep=",")

df["Time"] = df["Time"].div(1000)
df["Time"] = df["Time"] - df["Time"][0]

#df[" Worm 1"] = savgol_filter(df[" Worm 1"], 7, 3)

# df = df.set_index('Time')

ax = df.plot(x="Time", y=" Worm 1", color=[EPFLcolors.colors[0]], legend=False, logy=True)

#ax.plot([0, 24], [50, 50], '--', color=EPFLcolors.colors[4], lw=2)
#plt.text(23.5, 40, 'Threshold for touch detection', color=EPFLcolors.colors[4], ha='right')

ax.set_xlabel("Time [s]")
ax.set_ylabel("Delay in charging cycle duration compared \n to shortest cycle duration [ms]")
ax.set_xlim([0, 60])

# Make annotations
rectangles = {'1.' : mpatch.Rectangle((2.3,0.1), 2.7, 20000, color=EPFLcolors.colors[3], alpha=0.2, label='_nolegend_'),
              '2.' : mpatch.Rectangle((7.6,0.1), 1.6, 20000, color=EPFLcolors.colors[3], alpha=0.2, label='_nolegend_'),
              '3.' : mpatch.Rectangle((12.0,0.1), 2.3, 20000, color=EPFLcolors.colors[3], alpha=0.2, label='_nolegend_'),
              '4.' : mpatch.Rectangle((18.3,0.1), 2.3, 20000, color=EPFLcolors.colors[3], alpha=0.2, label='_nolegend_'),
              '5.' : mpatch.Rectangle((27.8,0.1), 4.4, 20000, color=EPFLcolors.colors[3], alpha=0.2, label='_nolegend_'),
              '6.' : mpatch.Rectangle((34.0,0.1), 4.6, 20000, color=EPFLcolors.colors[3], alpha=0.2, label='_nolegend_'),
              '7.' : mpatch.Rectangle((39.8,0.1), 4.4, 20000, color=EPFLcolors.colors[3], alpha=0.2, label='_nolegend_'),
              '8.' : mpatch.Rectangle((45.7,0.1), 4.2, 20000, color=EPFLcolors.colors[3], alpha=0.2, label='_nolegend_'),
              '9.' : mpatch.Rectangle((51.2,0.1), 2.2, 20000, color=EPFLcolors.colors[3], alpha=0.2, label='_nolegend_')}

for r in rectangles:
    ax.add_artist(rectangles[r])
    rx, ry = rectangles[r].get_xy()
    cx = rx + rectangles[r].get_width()/2.0
    cy = ry + rectangles[r].get_height()/2.0

    ax.annotate(r, (cx, cy), color='k',
                fontsize=8, ha='center', va='center')

ax.legend(bbox_to_anchor=(1.04, 1))
plt.show()

#import tikzplotlib
#tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\CPS_Test_Touch_1Worm.tex")

ax1 = df.plot(x="Time", y=" Worm 1", color=[EPFLcolors.colors[0]], legend=False)

ax1.set_xlabel("Time [s]")
ax1.set_ylabel("Delay in charging cycle duration compared \n to shortest cycle duration [ms]")
ax1.set_xlim([25, 55])
ax1.set_ylim([0, 100])

# Make annotations
rectangles = {'1.' : mpatch.Rectangle((2.3,0.1), 2.7, 195, color=EPFLcolors.colors[3], alpha=0.2, label='_nolegend_'),
              '2.' : mpatch.Rectangle((7.6,0.1), 1.6, 195, color=EPFLcolors.colors[3], alpha=0.2, label='_nolegend_'),
              '3.' : mpatch.Rectangle((12.0,0.1), 2.3, 195, color=EPFLcolors.colors[3], alpha=0.2, label='_nolegend_'),
              '4.' : mpatch.Rectangle((18.3,0.1), 2.3, 195, color=EPFLcolors.colors[3], alpha=0.2, label='_nolegend_'),
              '5.' : mpatch.Rectangle((27.8,0.1), 4.4, 195, color=EPFLcolors.colors[3], alpha=0.2, label='_nolegend_'),
              '6.' : mpatch.Rectangle((34.0,0.1), 4.6, 195, color=EPFLcolors.colors[3], alpha=0.2, label='_nolegend_'),
              '7.' : mpatch.Rectangle((39.8,0.1), 4.4, 195, color=EPFLcolors.colors[3], alpha=0.2, label='_nolegend_'),
              '8.' : mpatch.Rectangle((45.7,0.1), 4.2, 195, color=EPFLcolors.colors[3], alpha=0.2, label='_nolegend_'),
              '9.' : mpatch.Rectangle((51.2,0.1), 2.2, 195, color=EPFLcolors.colors[3], alpha=0.2, label='_nolegend_')}


for r in rectangles:
    ax1.add_artist(rectangles[r])
    rx, ry = rectangles[r].get_xy()
    cx = rx + rectangles[r].get_width()/2.0
    cy = ry + rectangles[r].get_height()/2.0

    ax1.annotate(r, (cx, cy), color='k',
                fontsize=8, ha='center', va='center')

plt.show()


mean_sig = np.mean(df.loc[(df['Time'] >= 22)
                     & (df['Time'] < 26)])
ranges = [[27.8, 34.0, 39.8, 45.7, 51.2], [4.4, 4.6, 4.4, 4.2, 2.2]]
snrs = []
for i in range(5):
    df_filt = df.loc[(df['Time'] >= ranges[0][i])
                     & (df['Time'] < ranges[0][i] + ranges[1][i])]
    snrs.append(signaltonoise(df_filt[" Worm 1"] - mean_sig)/(i+1))

print(np.mean(snrs))

#import tikzplotlib
#tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\CPS_Test_Touch_1Worm_closeup.tex")
