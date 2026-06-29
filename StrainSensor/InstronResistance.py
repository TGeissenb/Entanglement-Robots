# Import
import EPFLcolors
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter
from scipy import interpolate


def signaltonoise(a, axis=0, ddof=0):
    a = np.asanyarray(a)
    m = a.mean(axis)
    sd = a.std(axis=axis, ddof=ddof)
    return np.where(sd == 0, 0, m/sd)


carbonblack = False

if carbonblack:
    mat = "CarbonBlack"
    l = 175
else:
    mat = "SilverInk"
    l = 200

# reading csv file
df_instron = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Spined Phototransistor Worm\StrainSensor\20240626_" + mat + "_Instron.csv",
                        sep=",")

df_resistance = pd.read_csv(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Spined Phototransistor Worm\StrainSensor\20240626_" + mat + "_Resistance.csv",
                         sep=",")

fig, ax1 = plt.subplots(nrows=1, ncols=1)

t1 = np.linspace(0, 1, len(df_instron["Displacement"]))
t2 = np.linspace(0, 1, len(df_resistance["Resistance"]))
t = np.linspace(0.04, 1, 50)

f1 = interpolate.interp1d(t1, df_instron["Displacement"]/l)
f2 = interpolate.interp1d(t2, df_resistance["Resistance"])

ax1.plot(f1(t), f2(t), color=EPFLcolors.colors[0])

ax1.set_xlabel("Strain [-]")
ax1.set_ylabel("Resistance [Ohm]")
ax1.set_yscale('log')
#ax1.set_ylim([0, 2000])
plt.show()

# Make silver trace plot
fig, (ax, ax2) = plt.subplots(2, 1, sharex=True)

# plot the same data on both axes
ax.plot(f1(t), f2(t), color=EPFLcolors.colors[0])
ax2.plot(f1(t), f2(t), color=EPFLcolors.colors[0])

# zoom-in / limit the view to different portions of the data
ax2.set_xlim(0, 1) # most of the data
ax.set_xlim(0, 1) # outliers only
ax2.set_ylim(0, 2e3) # most of the data
ax.set_ylim(2e3, 1e9) # outliers only

# hide the spines between ax and ax2
ax.spines['bottom'].set_visible(False)
ax.xaxis.tick_top()
ax.set_yscale('log')
ax2.spines['top'].set_visible(False)
ax.tick_params(labeltop='off') # don't put tick labels at the top
ax2.xaxis.tick_bottom()

# Make the spacing between the two axes a bit smaller
plt.subplots_adjust(hspace=0.05)

# Add broken line
d = .015 # how big to make the diagonal lines in axes coordinates
# arguments to pass plot, just so we don't keep repeating them
kwargs = dict(transform=ax.transAxes, color='k', clip_on=False)
ax.plot((-d, +d), (-d, +d), **kwargs) # top-left diagonal
ax.plot((1-d, 1+d), (-d, +d), **kwargs) # top-right diagonal

kwargs.update(transform=ax2.transAxes) # switch to the bottom axes
ax2.plot((-d, +d), (1-d, 1+d), **kwargs) # bottom-left diagonal
ax2.plot((1-d, 1+d), (1-d, 1+d), **kwargs) # bottom-right diagonal

ax2.set_ylabel("Resistance [O]", loc="top")
ax2.set_xlabel("Strain [-]")

#import tikzplotlib
#tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\InstronStrainSilver.tex")

plt.show()

res = df_resistance["Resistance"]
filt = savgol_filter(res, 250, 1)

sig1_noise = res - filt

sig1 = np.mean(filt)

snr1 = (signaltonoise(sig1 + sig1_noise))
print(snr1)


plt.plot(t2, res)
plt.plot(t2, filt)
plt.plot(t2, sig1 + sig1_noise)
plt.show()

#import tikzplotlib
#tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\Phototransistor Spined Worm\InstronStrainSensor.tex")


