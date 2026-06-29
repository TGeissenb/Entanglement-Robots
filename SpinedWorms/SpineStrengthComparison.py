spined = {"Pink": [[201, 111, 91], [174, 106, 88]],
          "Violett": [[208, 125, 102], [218, 134, 110]],
          "Blue": [[226, 140, 111], [161, 85, 69]],
          "LightBlue": [[159, 84, 64]],
          "Orange": [[209, 127, 104], [177, 97, 76]],
          "White": [[194, 109, 90]]}
notspined = {"Pink": [[195, 109, 75], [179, 76, 63]],
             "Violett": [[128, 60, 52], [210, 97, 56]],
             "Blue": [[132, 53, 48], [201, 105, 64]],
             "Orange": [[163, 58, 54], [180, 107, 78]],
             "White": [[145, 83, 59], [196, 108, 79]]}

curl_spined = {"Pink": [529.1, 506.1],
               "Violett": [678.3, 831.9],
               "Blue": [657.6, 468.2],
               "LightBlue": [465.3],
               "Orange": [774.7],
               "White": [538.4]}
curl_notspined = {"Pink": [538.5, 625.9],
                  "Violett": [388.9, 670.2],
                  "Blue": [464.7, 458.1],
                  "Orange": [452.2],
                  "White": [493, 655.2]}

import EPFLcolors
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.lines import Line2D
import numpy as np

spined_sorted = []
for _, group in spined.items():
    for item in group:
        spined_sorted.append(item)
spined_sorted = np.array(spined_sorted)

notspined_sorted = []
for _, group in notspined.items():
    for item in group:
        notspined_sorted.append(item)
notspined_sorted = np.array(notspined_sorted)

curl_spined_sorted = []
for _, group in curl_spined.items():
    for item in group:
        curl_spined_sorted.append(item)
curl_spined_sorted = np.array(curl_spined_sorted)

curl_notspined_sorted = []
for _, group in curl_notspined.items():
    for item in group:
        curl_notspined_sorted.append(item)
curl_notspined_sorted = np.array(curl_notspined_sorted)

median_spined = np.median(spined_sorted, axis=0)
res_spined = spined_sorted.var(axis=0) ** 0.5

median_notspined = np.median(notspined_sorted, axis=0)
res_notspined = notspined_sorted.var(axis=0) ** 0.5

median_curl_spined = np.median(curl_spined_sorted, axis=0)
res_curl_spined = curl_spined_sorted.var(axis=0) ** 0.5

median_curl_notspined = np.median(curl_notspined_sorted, axis=0)
res_curl_notspined = curl_notspined_sorted.var(axis=0) ** 0.5

fig, ax = plt.subplots()
labels = ['', '0g', '', '10g', '', '20g', '']
plt.tick_params(
    axis='x',          # changes apply to the x-axis
    which='both',      # both major and minor ticks are affected
    bottom=False,      # ticks along the bottom edge are off
    top=False,         # ticks along the top edge are off
    labelbottom=True) # labels along the bottom edge are off
ax.set_xticklabels(labels)

#for color, group in spined.items():
#    for worm in group:
#        ax.plot([1, 2, 3], worm)

z_spined = np.polyfit([0, 10, 20], median_spined, 2)
z_notspined = np.polyfit([0, 10, 20], median_notspined, 2)
p_spined = np.poly1d(z_spined)
p_notspined = np.poly1d(z_notspined)

fit1 = ax.plot(np.linspace(1, 3, 100), p_spined(np.linspace(0, 20, 100)),
               color=EPFLcolors.colors[0], linewidth=1, linestyle='-')
fit2 = ax.plot(np.linspace(1, 3, 100), p_notspined(np.linspace(0, 20, 100)),
               color=EPFLcolors.colors[2], linewidth=1, linestyle='-')

violin2 = ax.violinplot(notspined_sorted, showmeans=False, showmedians=True, showextrema=True)
violin1 = ax.violinplot(spined_sorted, showmeans=False, showmedians=True, showextrema=True)

for pc in violin1['bodies']:
    pc.set_facecolor(EPFLcolors.colors[0])
    pc.set_edgecolor('black')
for partname in ('cbars', 'cmins', 'cmaxes', 'cmedians'):
    vp = violin1[partname]
    vp.set_edgecolor(EPFLcolors.colors[0])
    vp.set_linewidth(1)

for pc in violin2['bodies']:
    pc.set_facecolor(EPFLcolors.colors[2])
    pc.set_edgecolor('black')
for partname in ('cbars', 'cmins', 'cmaxes', 'cmedians'):
    vp = violin2[partname]
    vp.set_edgecolor(EPFLcolors.colors[2])
    vp.set_linewidth(1)

ax.set_xlim([0.5, 3.5])
ax.set_ylim(ymin=0)
ax.set_xlabel("External Load [g]")
ax.set_ylabel("Vertial position of lowest point of the curled\nworm under gravity and external load [mm]")

labels = []
labels.append((mpatches.Patch(color=EPFLcolors.colors[0], alpha=0.3), "Thread-reinforced"))
labels.append((mpatches.Patch(color=EPFLcolors.colors[2], alpha=0.3), "No reinforcement"))
labels.append((Line2D([0], [0], linestyle='-', color=EPFLcolors.colors[0]),
               "Polynomial fitted medians\nfor thread reinforcement"))
labels.append((Line2D([0], [0], linestyle='-', color=EPFLcolors.colors[2]),
               "Polynomial fitted medians\nfor no reinforcement"))
plt.legend(*zip(*labels), loc=1)

#plt.show()

import tikzplotlib
tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\CPS_Test_Strength.tex")


fig, ax = plt.subplots()

violin2 = ax.violinplot(curl_notspined_sorted, showmeans=False, showmedians=True, showextrema=True)
violin1 = ax.violinplot(curl_spined_sorted, showmeans=False, showmedians=True, showextrema=True)

for pc in violin1['bodies']:
    pc.set_facecolor(EPFLcolors.colors[0])
    pc.set_edgecolor('black')
for partname in ('cbars', 'cmins', 'cmaxes', 'cmedians'):
    vp = violin1[partname]
    vp.set_edgecolor(EPFLcolors.colors[0])
    vp.set_linewidth(1)

for pc in violin2['bodies']:
    pc.set_facecolor(EPFLcolors.colors[2])
    pc.set_edgecolor('black')
for partname in ('cbars', 'cmins', 'cmaxes', 'cmedians'):
    vp = violin2[partname]
    vp.set_edgecolor(EPFLcolors.colors[2])
    vp.set_linewidth(1)

ax.set_xlim([0, 2])
ax.set_ylim([0, 1000])
ax.set_ylabel("Cumulative Curling Angle [°]")

labels = []
labels.append((mpatches.Patch(color=EPFLcolors.colors[0], alpha=0.3), "Thread-reinforced"))
labels.append((mpatches.Patch(color=EPFLcolors.colors[2], alpha=0.3), "No reinforcement"))
plt.legend(*zip(*labels), loc=1)

plt.show()

print("Reinforced median: {0:.2f}°".format(median_curl_spined))
print("Non-Reinforced median: {0:.2f}°".format(median_curl_notspined))
#import tikzplotlib
#tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\CPS_Test_Strength_Curl.tex")
