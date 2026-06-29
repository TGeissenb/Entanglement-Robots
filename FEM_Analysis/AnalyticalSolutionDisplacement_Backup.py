import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
import scipy.optimize
from matplotlib.colors import ListedColormap
import matplotlib.patches as mpatches
from scipy.optimize import newton, fsolve
import json
import os

import EPFLcolors
from utils import matrix_padding, mean
import tikzplotlib

# Colors
top = mpl.colormaps['Blues'].resampled(128)
bottom = mpl.colormaps['Reds'].resampled(128)

newcolors = np.vstack((top(np.linspace(1, 0, 128)),
                       bottom(np.linspace(0, 1, 128))))
newcmp = ListedColormap(newcolors, name='RedBlue')

plt.style.use('dark_background')

plots = True
save_plots = False

# Discretization
disc_t = 0.01
disc_r = 0.01

# Inputs
p_i = 0.210
p_o = 0

E = 0.4485
nu = 0.47

R = 3
d = 1
r = 1
l = 220

# Hyperparams
tol = 1 * np.pi/180
max_itr = 100

c1_lim = [1e0, 1e3]
c2_lim = [1e-4, 1e2]
c3_lim = [0, 2]

if os.path.exists(r"C:\Users\tobia\PycharmProjects\MasterThesis\FEM_Analysis\hyperparameter.json"):
    with open(r"C:\Users\tobia\PycharmProjects\MasterThesis\FEM_Analysis\hyperparameter.json", 'r') as f:
        parameter_tuning = json.load(f)
else:
    parameter_tuning = []

theta = np.arange(disc_t, 2*np.pi, disc_t)

# Analytical solution for wall thickness
t = ((R * np.sin(- 2*np.arctan2((np.sqrt(R**2/np.tan(theta)**2 - d**2 + R**2) + R/np.tan(theta)*(theta-np.pi)/abs(theta-np.pi)), (d+R)))
          * 1/np.sin(theta)*(theta-np.pi)/abs(theta-np.pi)) - r)

if plots:
    plt.plot(theta, t)
    plt.xlabel('Theta [rad]')
    plt.ylabel('t [mm]')
    if save_plots:
        tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\Analytical_Model\Wall_Thickness.tex")
    else:
        plt.show()

# Compute stresses using Lamé's formula for linear elasticity dependent of thickness t(theta) and radial position k
sigma_r = []
sigma_t = []
sigma_a = []
for ti in t:
    radial_coordinate = np.arange(r, r+ti, disc_r)
    stress_r_dist = []
    stress_t_dist = []
    stress_a_dist = []
    for k in radial_coordinate:
        # Lamé's formula
        stress_r_dist.append((r**2 * p_i - (r+ti)**2 * p_o) / ((r+ti)**2 - r**2) - ((p_i - p_o) * r**2 * (r+ti)**2) / (((r+ti)**2 - r**2) * k**2))
        stress_t_dist.append((r**2 * p_i - (r+ti)**2 * p_o) / ((r+ti)**2 - r**2) + ((p_i - p_o) * r**2 * (r+ti)**2) / (((r+ti)**2 - r**2) * k**2))
        stress_a_dist.append((r**2 * (p_i - p_o)) / ((r+ti)**2 - r**2))
    sigma_r.append(stress_r_dist)
    sigma_t.append(stress_t_dist)
    sigma_a.append(stress_a_dist)

# Pad stress matrices
sigma_r = np.array(matrix_padding(sigma_r))
sigma_t = np.array(matrix_padding(sigma_t))
sigma_a = np.array(matrix_padding(sigma_a))

if plots:
    min_stress = np.nanmin(sigma_a) # min(np.nanmin(sigma_r), np.nanmin(sigma_t), np.nanmin(sigma_a))
    max_stress = np.nanmax(sigma_a) # max(np.nanmax(sigma_r), np.nanmax(sigma_t), np.nanmax(sigma_a))
    lim_stress = max(abs(min_stress), abs(max_stress))

    fig = plt.figure(figsize=(8, 4.5))
    plt.rcParams.update({'font.size': 16})
    ax1 = plt.subplot(projection="polar")
    circ = mpatches.Circle((0, 0), np.ceil(R + d), facecolor=EPFLcolors.colors[5], transform=ax1.transData._b)
    ax1.add_patch(circ)
    pc = ax1.pcolormesh(theta, np.arange(r, r+max(t), disc_r), np.array(sigma_a).T, shading='nearest', cmap=newcmp,
                        vmin=-lim_stress, vmax=lim_stress)
    #plt.title("Axial stress")
    bar = fig.colorbar(pc)
    bar.set_label(r'Axial stress [$\frac{N}{mm^2}$]')
    if save_plots:
        plt.savefig(
            r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\Analytical_Model\Axial_Stress.png")
    else:
        plt.show()

    fig = plt.figure(figsize=(8, 4.5))
    ax1 = plt.subplot(projection="polar")
    circ = mpatches.Circle((0, 0), np.ceil(R + d), facecolor=EPFLcolors.colors[5], transform=ax1.transData._b)
    ax1.add_patch(circ)
    pc = ax1.pcolormesh(theta, np.arange(r, r+max(t), disc_r), np.array(sigma_r).T, shading='nearest', cmap=newcmp,
                        vmin=-lim_stress, vmax=lim_stress)
    #plt.title("Radial stress")
    bar = fig.colorbar(pc)
    bar.set_label(r'Radial stress [$\frac{N}{mm^2}$]')
    if save_plots:
        plt.savefig(
            r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\Analytical_Model\Radial_Stress.png")
    else:
        plt.show()

    fig = plt.figure(figsize=(8, 4.5))
    ax1 = plt.subplot(projection="polar")
    circ = mpatches.Circle((0, 0), np.ceil(R + d), facecolor=EPFLcolors.colors[5], transform=ax1.transData._b)
    ax1.add_patch(circ)
    pc = ax1.pcolormesh(theta, np.arange(r, r+max(t), disc_r), np.array(sigma_t).T, shading='nearest', cmap=newcmp,
                        vmin=-lim_stress, vmax=lim_stress)
    #plt.title("Circumferential stress")
    bar = fig.colorbar(pc)
    bar.set_label(r'Circumferential stress [$\frac{N}{mm^2}$]')
    if save_plots:
        plt.savefig(
            r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\Analytical_Model\Circumferential_Stress.png")
    else:
        plt.show()

# Linear elastic model
strain_r = 1/E * sigma_r - nu/E * sigma_t - nu/E * sigma_a
strain_t = 1/E * sigma_t - nu/E * sigma_r - nu/E * sigma_a
strain_a = 1/E * sigma_a - nu/E * sigma_r - nu/E * sigma_t

if plots:
    min_strain = min(np.nanmin(strain_r), np.nanmin(strain_t), np.nanmin(strain_a))
    max_strain = max(np.nanmax(strain_r), np.nanmax(strain_t), np.nanmax(strain_a))
    lim_strain = max(abs(min_strain), abs(max_strain))

    fig = plt.figure(figsize=(8, 4.5))
    ax1 = plt.subplot(projection="polar")
    circ = mpatches.Circle((0, 0), np.ceil(R + d), facecolor=EPFLcolors.colors[5], transform=ax1.transData._b)
    ax1.add_patch(circ)
    pc = ax1.pcolormesh(theta, np.arange(r, r+max(t), disc_r), np.array(strain_a).T, shading='nearest', cmap=newcmp,
                        vmin=-lim_strain, vmax=lim_strain)
    #plt.title("Axial strain")
    bar = fig.colorbar(pc)
    bar.set_label('Axial strain [-]')
    if save_plots:
        plt.savefig(
            r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\Analytical_Model\Axial_Strain.png")
    else:
        plt.show()

    fig = plt.figure(figsize=(8, 4.5))
    ax1 = plt.subplot(projection="polar")
    circ = mpatches.Circle((0, 0), np.ceil(R + d), facecolor=EPFLcolors.colors[5], transform=ax1.transData._b)
    ax1.add_patch(circ)
    pc = ax1.pcolormesh(theta, np.arange(r, r+max(t), disc_r), np.array(strain_r).T, shading='nearest', cmap=newcmp,
                        vmin=-lim_strain, vmax=lim_strain)
    #plt.title("Radial strain")
    bar = fig.colorbar(pc)
    bar.set_label('Radial strain [-]')
    if save_plots:
        plt.savefig(
            r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\Analytical_Model\Radial_Strain.png")
    else:
        plt.show()

    fig = plt.figure(figsize=(8, 4.5))
    ax1 = plt.subplot(projection="polar")
    circ = mpatches.Circle((0, 0), np.ceil(R + d), facecolor=EPFLcolors.colors[5], transform=ax1.transData._b)
    ax1.add_patch(circ)
    pc = ax1.pcolormesh(theta, np.arange(r, r+max(t), disc_r), np.array(strain_t).T, shading='nearest', cmap=newcmp,
                        vmin=-lim_strain, vmax=lim_strain)
    #plt.title("Circumferential strain")
    bar = fig.colorbar(pc)
    bar.set_label('Circumferential strain [-]')
    if save_plots:
        plt.savefig(
            r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\Analytical_Model\Circumferential_Strain.png")
    else:
        plt.show()

    plt.rcParams.update({'font.size': 10})

# ToDo: Prefix average over radial component
#strain_a = np.nanmean(strain_a, axis=1)
#strain_thin = strain_a[0]
#strain_thick = strain_a[int(len(strain_a)/2)]

# Fit plane to strain field to enforce planar cross-section boundary condition
A = np.zeros((strain_a.size, 4))
for row in range(strain_a.shape[0]):
    if len(strain_a.shape) > 1:
        for col in range(strain_a.shape[1]):
            A[row * len(strain_a[row]) + col, :] = \
                [(r + disc_r * col) * np.cos(theta[row]), (r + disc_r * col) * np.sin(theta[row]), 1,
                 strain_a[row][col]]
    else:
        A[row, :] = \
            [(r + t[row]/2) * np.cos(theta[row]), (r + t[row]/2) * np.sin(theta[row]), 1,
             strain_a[row]]

A = A[~np.isnan(A).any(axis=1)]

b = A[:, 3]
A = A[:, 0:3]

fit = np.matmul(np.linalg.inv(np.matmul(A.T, A)), np.matmul(A.T, b))
"""
def obj(val, *params):
    X, Y, Z = params
    a, b, c = val

    err = (a * X + b * Y - Z + c)
    print("Newton Error: " + str(np.sum(err)))
    return np.sum(err)

result = newton(obj, fit, args=(A[:, 0], A[:, 1], b), maxiter=1000)
print(fit)
fit = result
print(fit)
"""
if plots:
    ax = plt.figure().add_subplot(projection='3d')
    if len(strain_a.shape) > 1:
        for i, tau in enumerate(theta):
            ax.plot(np.linspace(r, r + t[i], len(strain_a[i])) * np.cos(tau), np.linspace(r, r + t[i], len(strain_a[i])) * np.sin(tau), strain_a[i])
    else:
        ax.plot((r + t/2) * np.cos(theta), (r + t/2) * np.sin(theta), strain_a)
        ax.scatter(A[:, 0], A[:, 1])

X, Y = np.meshgrid(np.arange(-R, R), np.arange(-R, R))
Z = np.zeros(X.shape)
for k in range(X.shape[0]):
    for c in range(X.shape[1]):
        Z[k, c] = fit[0] * X[k, c] + fit[1] * Y[k, c] + fit[2]

if plots:
    ax.plot_wireframe(X, Y, Z, color='k')

    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Axial Strain')
    if save_plots:
        tikzplotlib.save(
            r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\Analytical_Model\Fitted_Plane.tex")
    else:
        plt.show()

# Use fitted plane
strain_thin = fit[2] + fit[0] * (r + t[0]/2)
strain_thick = fit[2] + fit[0] * (- r - t[int(len(strain_a)/2)]/2)

center = (((r + t[0]/2) * (1 + strain_thick) + (r + t[int(len(strain_a)/2)]/2) * (1 + strain_thin)) /
          (strain_thin - strain_thick))
print(center)
center2 = (1+fit[2])/fit[0]
print(center2)
#print("Curling center {0:.2f}mm from air channel of the worm".format(center))

curl = (1 + strain_thin) * l / (center + r + t[0]/2)
print("Pressure: {0:.3f}kPa - Worm Curl: {1:.2f}°".format(p_i * 1000, curl * 180/np.pi))

if plots:
    phi = np.arange(0, curl, 0.001)
    plt.plot(center * np.cos(phi), center * np.sin(phi), c="k")
    plt.plot((center+2*R) * np.cos(phi), (center+2*R) * np.sin(phi), c="k")
    plt.plot([(center) * np.cos(curl), (center+2*R) * np.cos(curl)],
                   [(center) * np.sin(curl), (center+2*R) * np.sin(curl)], c="k")

    plt.plot((center+R+d-r) * np.cos(phi), (center+R+d-r) * np.sin(phi), c="b")
    plt.plot((center+R+d+r) * np.cos(phi), (center+R+d+r) * np.sin(phi), c="b")
    plt.axis("equal")
    plt.axis("off")

    if save_plots:
        tikzplotlib.save(
            r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\Analytical_Model\Curl.tex")
    else:
        plt.show()
"""
# Reinforced worm
strain_thick = 0
center = (((r + t[0]/2) * (1 + strain_thick) + (r + t[int(len(strain_a)/2)]) * (1 + strain_thin)) /
          (strain_thin - strain_thick))
print("Reinforced Worm: Curling center {0:.2f}mm from air channel of the worm".format(center))

curl = (1 + strain_thin) * l / (center + r + t[0]/2)
print("Reinforced Worm: Worm Curl: {0:.2f}°".format(curl *180/np.pi))


phi = np.arange(0, curl, 0.001)

if plots:
plt.plot(center * np.cos(phi), center * np.sin(phi), c="k")
plt.plot((center+2*R) * np.cos(phi), (center+2*R) * np.sin(phi), c="k")
plt.plot([(center) * np.cos(curl), (center+2*R) * np.cos(curl)],
       [(center) * np.sin(curl), (center+2*R) * np.sin(curl)], c="k")

plt.plot((center+R+d-r) * np.cos(phi), (center+R+d-r) * np.sin(phi), c="b")
plt.plot((center+R+d+r) * np.cos(phi), (center+R+d+r) * np.sin(phi), c="b")
plt.axis("equal")
plt.axis("off")

plt.show()
"""
