wired = {"Orange": 180, "Blue": [75, 65], "Green": 45}
notwired = {"Blue": [35, 20], "Green": 15, "Yellow": 25, "White": 35, "Orange": 35}

curl_wired = {"Orange": 532.2, "Blue": [434.2, 483.2], "Green": 325.6}
curl_notwired = {"Blue": 326.8, "Green": 300.2, "White": 326.1}

import EPFLcolors
import matplotlib.pyplot as plt
import numpy as np

wired_sorted = []
for _, group in wired.items():
    if type(group) is list:
        for item in group:
            wired_sorted.append(item)
    else:
        wired_sorted.append(group)

notwired_sorted = []
for _, group in notwired.items():
    if type(group) is list:
        for item in group:
            notwired_sorted.append(item)
    else:
        notwired_sorted.append(group)

curl_wired_sorted = []
for _, group in curl_wired.items():
    if type(group) is list:
        for item in group:
            curl_wired_sorted.append(item)
    else:
        curl_wired_sorted.append(group)

curl_notwired_sorted = []
for _, group in curl_notwired.items():
    if type(group) is list:
        for item in group:
            curl_notwired_sorted.append(item)
    else:
        curl_notwired_sorted.append(group)

mean_wired = sum(wired_sorted) / len(wired_sorted)
variance_wired = sum([((x - mean_wired) ** 2) for x in wired_sorted]) / len(wired_sorted)
res_wired = variance_wired ** 0.5

mean_notwired = sum(notwired_sorted) / len(notwired_sorted)
variance_notwired = sum([((x - mean_notwired) ** 2) for x in notwired_sorted]) / len(notwired_sorted)
res_notwired = variance_notwired ** 0.5

mean_curl_wired = sum(curl_wired_sorted) / len(curl_wired_sorted)
variance_curl_wired = sum([((x - mean_curl_wired) ** 2) for x in curl_wired_sorted]) / len(curl_wired_sorted)
res_curl_wired = variance_curl_wired ** 0.5

mean_curl_notwired = sum(curl_notwired_sorted) / len(curl_notwired_sorted)
variance_curl_notwired = sum([((x - mean_curl_notwired) ** 2) for x in curl_notwired_sorted]) / len(curl_notwired_sorted)
res_curl_notwired = variance_curl_notwired ** 0.5

fig, ax = plt.subplots()
labels = ['', '', 'Included Thread', '', 'No Thread', '', '']
ax.set_xticklabels(labels)

#eb = ax.errorbar([1, 2], [mean_wired, mean_notwired],
#                 [res_wired, res_notwired], color=EPFLcolors.colors[0],
#                 linestyle='None', marker='.', capsize=5, capthick=2)
ax.violinplot(wired_sorted, showmeans=False, showmedians=True, showextrema=True, positions=[1])
ax.violinplot(notwired_sorted, showmeans=False, showmedians=True, showextrema=True, positions=[2])
#eb[-1][0].set_linestyle('--')
ax.set_xlim([0, 3])
ax.set_ylim(ymin=0)
ax.set_ylabel("Lifted mass [g]")

plt.show()

#import tikzplotlib
#tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\CPS_Test_Strength.tex")

fig, ax = plt.subplots()
ax.set_xticklabels(labels)

eb = ax.errorbar([1, 2], [mean_curl_wired, mean_curl_notwired],
                 [res_curl_wired, res_curl_notwired], color=EPFLcolors.colors[0],
                 linestyle='None', marker='.', capsize=5, capthick=2)
eb[-1][0].set_linestyle('--')
ax.set_xlim([0, 3])
ax.set_ylim(ymin=0)
ax.set_ylabel("Cumulative Curling Angle [°]")

plt.show()

#import tikzplotlib
#tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\CPS_Test_Curl_Strength.tex")
