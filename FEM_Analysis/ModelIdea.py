import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_agg import FigureCanvasAgg as FigureCanvas
import cv2

#plt.style.use('dark_background')

max_bend = 500
bend = np.concatenate([np.linspace(0.001, 10, 5), np.linspace(11, max_bend, 195)])
bend = np.deg2rad(bend)
length = 220
R = 9
d = 3
r = 3

outvid1 = cv2.VideoWriter(r"C:\Users\tobia\Uni\Studium\Skripten\Master-Thesis\07 Simulation\Abaqus Presentation\NonLinear.mp4",
                         cv2.VideoWriter_fourcc(*'mp4v'),
                         30, (640, 480))

outvid2 = cv2.VideoWriter(r"C:\Users\tobia\Uni\Studium\Skripten\Master-Thesis\07 Simulation\Abaqus Presentation\Linear.mp4",
                         cv2.VideoWriter_fourcc(*'mp4v'),
                         30, (640, 480))

fig, ax = plt.subplots(nrows=1, ncols=1)
fig2, ax2 = plt.subplots(nrows=1, ncols=1)

for curl in bend:
    phi = np.linspace(0, curl, 1000)
    center = length/curl

    ax.cla()
    ax.set_xlim([-200, 100])
    ax.set_ylim([-70, 230])
    ax.axis("off")

    for k in np.linspace(0, 2 * R, 50):
        ax.plot((center + k) * np.cos(phi) - center, (center + k) * np.sin(phi), c="w")

    for k in np.linspace(0, R + d - r, 10):
        ax.plot((center + k) * np.cos(phi) - center, (center + k) * np.sin(phi), c="r", alpha=0.2*curl/max_bend + 0.1)
    for k in np.linspace(R + d + r, 2 * R, 10):
        ax.plot((center + k) * np.cos(phi) - center, (center + k) * np.sin(phi), c="r", alpha=0.8*curl/max_bend + 0.1)

    ax.plot([(center + R + d - r) * np.cos(phi[-13]) - center, (center + R + d + r) * np.cos(phi[-13]) - center],
            [(center + R + d - r) * np.sin(phi[-13]), (center + R + d + r) * np.sin(phi[-13])], c="r", alpha=0.5*curl/max_bend + 0.1)
    ax.plot([(center + R + d - r) * np.cos(phi[-7]) - center, (center + R + d + r) * np.cos(phi[-7]) - center],
            [(center + R + d - r) * np.sin(phi[-7]), (center + R + d + r) * np.sin(phi[-7])], c="r",
            alpha=0.5 * curl / max_bend + 0.1)


    ax.plot(center * np.cos(phi) - center, center * np.sin(phi), c="k")
    ax.plot((center + 2 * R) * np.cos(phi) - center, (center + 2 * R) * np.sin(phi), c="k")
    ax.plot([(center) * np.cos(curl) - center, (center + 2 * R) * np.cos(curl) - center],
             [(center) * np.sin(curl), (center + 2 * R) * np.sin(curl)], c="k")

    ax.plot((center + R + d - r) * np.cos(phi[0:-20]) - center, (center + R + d - r) * np.sin(phi[0:-20]), c="b")
    ax.plot((center + R + d + r) * np.cos(phi[0:-20]) - center, (center + R + d + r) * np.sin(phi[0:-20]), c="b")
    ax.plot([(center + R + d - r) * np.cos(phi[-20]) - center, (center + R + d + r) * np.cos(phi[-20]) - center],
            [(center + R + d - r) * np.sin(phi[-20]), (center + R + d + r) * np.sin(phi[-20])], c="b")

    canvas = FigureCanvas(fig)
    canvas.draw()
    mat = np.array(canvas.renderer._renderer)
    mat = cv2.cvtColor(mat, cv2.COLOR_RGB2BGR)
    outvid1.write(mat)

    y = np.linspace(0, length, 1000)
    x = -50 * curl * y ** 4 / length ** 4

    ax2.cla()
    ax2.set_xlim([-200, 100])
    ax2.set_ylim([-70, 230])
    ax2.axis("off")

    ax2.plot(x + R, y, c='k')
    ax2.plot(x[0:-int(curl*12)-1] - R, y[0:-int(curl*12)-1], c='k')
    ax2.plot([x[-1] + R, x[-int(curl*12)-1] - R], [y[-1], y[-int(curl*12)-1]], c='k')

    ax2.plot(x[0:-20] + d + r, y[0:-20], c='b')
    ax2.plot(x[0:-21 - int(curl * 3)] + d - r, y[0:-21 - int(curl * 3)], c='b')
    ax2.plot([x[-20] + d + r, x[-21 - int(curl * 3)] + d - r], [y[-20], y[-21 - int(curl * 3)]], c='b')

    canvas = FigureCanvas(fig2)
    canvas.draw()
    mat2 = np.array(canvas.renderer._renderer)
    mat2 = cv2.cvtColor(mat2, cv2.COLOR_RGB2BGR)
    outvid2.write(mat2)

outvid1.release()
outvid2.release()
cv2.destroyAllWindows()
