import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import ConvexHull
from scipy.optimize import fsolve
import EPFLcolors

file1 = open(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\06 FEM\Abaqus Whole Worm\Worm_Linear_2.txt", 'r')
file2 = open(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\06 FEM\Abaqus Whole Worm\Worm_Nonlinear_1_85.txt", 'r')

files = [file1, file2]

initial_condition_plotted = False

# Plot nodal positions in 3D
fig = plt.figure(figsize=(12, 8))
#ax1 = plt.subplot(projection="3d")
ax1 = plt.subplot()

for i, file in enumerate(files):
    Lines = file.readlines()

    scaling = 1000

    # Store node positions
    xyz = []
    uvw = []

    # Read file
    for line in Lines:
        """
        id = line[15:25].strip()
        x = line[25:41].strip()
        y = line[41:58].strip()
        z = line[58:73].strip()
        u = line[73:89].strip()
        v = line[89:105].strip()
        w = line[105:121].strip()
        """
        id = line[21:31].strip()
        x = line[31:47].strip()
        y = line[47:64].strip()
        z = line[64:79].strip()
        u = line[79:95].strip()
        v = line[95:111].strip()
        w = line[111:127].strip()

        # print("Id: {} \t x: {} \t y: {} \t z:{} \t u: {} \t v: {} \t w: {}".format(id, x, y, z, u, v, w))

        try:
            xyz.append([-float(x) *scaling, float(z) *scaling, -float(y) *scaling])
            uvw.append([-float(u) *scaling, float(w) *scaling, -float(v) *scaling])
        except:
            pass

    # Convert to numpy array
    xyz = np.array(xyz)
    uvw = np.array(uvw)

    # Get bounding box of initial worm
    print("U: \t {} \t {}".format(uvw.min(0)[0], uvw.max(0)[0]))
    print("V: \t {} \t {}".format(uvw.min(0)[1], uvw.max(0)[1]))
    print("W: \t {} \t {}".format(uvw.min(0)[2], uvw.max(0)[2]))

    #ax1.scatter(xyz[::13, 0], xyz[::13, 1], xyz[::13, 2], s=0.01, marker='.', edgecolors=None, color=EPFLcolors.colors[0])
    #ax1.scatter(uvw[::13, 0], uvw[::13, 1], uvw[::13, 2], s=0.01, marker='.', edgecolors=None, color=EPFLcolors.colors[2+i])

    if not initial_condition_plotted:
        hull = ConvexHull(xyz[:, 0:2])
        vertices = np.append(hull.vertices, hull.vertices[0])
        ax1.plot(xyz[vertices, 0], xyz[vertices, 1], color=EPFLcolors.colors[0])
        ax1.fill(xyz[vertices, 0], xyz[vertices, 1], color=EPFLcolors.colors[0], alpha=0.5, label='_nolegend_')
        initial_condition_plotted = True

    hull = ConvexHull(uvw[:, 0:2])
    ax1.plot(uvw[hull.vertices, 0], uvw[hull.vertices, 1], color=EPFLcolors.colors[2+i])
    ax1.fill(uvw[hull.vertices, 0], uvw[hull.vertices, 1], color=EPFLcolors.colors[2+i], alpha=0.5, label='_nolegend_')


    def func(x):
        R, r, alpha = x
        return [np.sin(alpha) * R - uvw.max(0)[1],
                (1 - np.cos(alpha)) * r - uvw.max(0)[0],
                R - r - 8]


    root = fsolve(func, [900, 800, 0.1])

    #ax1.plot([root[0], 0], [0, 0], color="black", label='_nolegend_')
    #ax1.plot([uvw.max(0)[0], root[0]], [uvw.max(0)[1], 0], color="black", label='_nolegend_')
    #ax1.text(root[0] - 250 + 360/np.pi*root[2], 10, "{0:.2f}°".format(root[2] * 180/np.pi))

#theta = np.linspace(0, 6.37 * np.pi/180, 100)
#ax1.plot(2028.57 - 2028.57 * np.cos(theta), 2028.57 * np.sin(theta), linewidth=7, color=EPFLcolors.colors[1])

#theta = np.linspace(0, 46 * np.pi/180, 100)
#ax1.plot(274 - 274 * np.cos(theta), 274 * np.sin(theta), linewidth=6, color=EPFLcolors.colors[1])
#ax1.plot([0, 274], [0, 0], color="black", label='_nolegend_', zorder=1)
#ax1.plot([274 - 274 * np.cos(theta[-1]), 274], [274 * np.sin(theta[-1]), 0], color="black", label='_nolegend_', zorder=1)
#ax1.text(274 - 100, 10, "{0:.2f}°".format(46))

ax1.legend(["Undeformed nodes", "Linearly deformed nodes", "Non-linearly deformed nodes"])
ax1.set_xlabel("X [mm]")
ax1.set_ylabel("Y [mm]")
#ax1.set_zlabel("Z [mm]")

ax1.axis("equal")

plt.show()

#import tikzplotlib
#tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\FEM_Abaqus_LinearNonlinear_Nodes.tex")

