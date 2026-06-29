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

from HyperparameterSearch import goldensection

# Colors
top = mpl.colormaps['Blues'].resampled(128)
bottom = mpl.colormaps['Reds'].resampled(128)

newcolors = np.vstack((top(np.linspace(1, 0, 128)),
                       bottom(np.linspace(0, 1, 128))))
newcmp = ListedColormap(newcolors, name='RedBlue')

plots = False
save_plots = False
tracking = False

psis = [10, 15, 20, 25]

# Discretization
disc_t = 0.01
disc_r = 0.01

# Inputs
#p_i = 0.140
p_o = 0

E = 0.4485
nu = 0.47

R = 2 # 2, 3, 3.5
d = 0.5 # 0.5, 1.5, 1.5
r = 1
l = 232 # 232, 220, 173

config = [{"R": 2, "d": 0.5, "r": 1, "l": 232, "curl": [36.30, 48.92, 531.77, 1820]},
          {"R": 3, "d": 1.5, "r": 1, "l": 220, "curl": [31.94, 379.80, 1028.68, 1321.78]},
          {"R": 3.5, "d": 1.5, "r": 1, "l": 173, "curl": [23.65, 34.63, 77.79, 273.39]}]

# Hyperparams
tol = 1 * np.pi/180
max_itr = 100

if os.path.exists(r"C:\Users\tobia\PycharmProjects\MasterThesis\FEM_Analysis\hyperparameter.json"):
    with open(r"C:\Users\tobia\PycharmProjects\MasterThesis\FEM_Analysis\hyperparameter.json", 'r') as f:
        parameter_tuning = json.load(f)
else:
    parameter_tuning = []

if os.path.exists(r"C:\Users\tobia\PycharmProjects\MasterThesis\FEM_Analysis\Optimization_Log.json"):
    with open(r"C:\Users\tobia\PycharmProjects\MasterThesis\FEM_Analysis\Optimization_Log.json", 'r') as f:
        limits = json.load(f)
        c1_lim = limits[-1]["c1"]
        c2_lim = limits[-1]["c2"]
        c3_lim = limits[-1]["c3"]
else:
    limits = []
    c1_lim = [0, 1]
    c2_lim = [0, 0.5]
    c3_lim = [0, 0.5]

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

for iter_num in range(25):
    print("\nIteration: {0:d}!\n".format(iter_num + 1))
    print("Limits:\nC1: [{0:.5f}, {1:.5f}]\nC2: [{2:.5f}, {3:.5f}]\nC3: [{4:.5f}, {5:.5f}]\n"
          .format(c1_lim[0], c1_lim[1], c2_lim[0], c2_lim[1], c3_lim[0], c3_lim[1]))

    squared_errors = []

    c1s = [c1_lim[0], c1_lim[1] - 0.618 * (c1_lim[1] - c1_lim[0]), c1_lim[0] + 0.618 * (c1_lim[1] - c1_lim[0]), c1_lim[1]]
    c2s = [c2_lim[0], c2_lim[1] - 0.618 * (c2_lim[1] - c2_lim[0]), c2_lim[0] + 0.618 * (c2_lim[1] - c2_lim[0]), c2_lim[1]]
    c3s = [c3_lim[0], c3_lim[1] - 0.618 * (c3_lim[1] - c3_lim[0]), c3_lim[0] + 0.618 * (c3_lim[1] - c3_lim[0]), c3_lim[1]]

    for c1 in c1s:
        for c2 in c2s:
            for c3 in c3s:
                print("\nNew Coefficients: C1: {0:.5f}, C2: {1:.5f}, C3: {2:.5f}".format(c1, c2, c3))
                squared_err = 0.0
                num_div = 0

                for conf in config:
                    R = conf["R"]
                    d = conf["d"]
                    r = conf["r"]
                    l = conf["l"]
                    print("Geometry: R: {0:.2f}, d: {1:.2f}, r: {2:.2f}, l: {3:.2f}".format(R, d, r, l))

                    for pind, psi in enumerate(psis):
                        p_i = 0.007 * psi

                        curl = 0
                        incr = 1e6
                        itr = 0
                        while abs(incr) > tol:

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
                                    stress_a_dist.append(c1 * (c2 * np.power(curl, 2) + c3 * curl + 1) * (r ** 2 * (p_i - p_o)) / ((r + ti) ** 2 - r ** 2))
                                sigma_r.append(stress_r_dist)
                                sigma_t.append(stress_t_dist)
                                sigma_a.append(stress_a_dist)

                            # Pad stress matrices
                            sigma_r = np.array(matrix_padding(sigma_r))
                            sigma_t = np.array(matrix_padding(sigma_t))
                            sigma_a = np.array(matrix_padding(sigma_a))

                            if plots:
                                min_stress = min(np.nanmin(sigma_r), np.nanmin(sigma_t), np.nanmin(sigma_a))
                                max_stress = max(np.nanmax(sigma_r), np.nanmax(sigma_t), np.nanmax(sigma_a))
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
                                pc = ax1.pcolormesh(theta, np.arange(r, r+max(t), disc_r), np.array(sigma_r).T * 1e6, shading='nearest', cmap=newcmp,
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
                                pc = ax1.pcolormesh(theta, np.arange(r, r+max(t), disc_r), np.array(sigma_t).T * 1e6, shading='nearest', cmap=newcmp,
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
                            #print("Curling center {0:.2f}mm from air channel of the worm".format(center))

                            incr = (1 + strain_thin) * l / (center + r + t[0]/2) - curl
                            curl = (1 + strain_thin) * l / (center + r + t[0]/2)
                            if tracking:
                                print("Iteration: {0:d} - Pressure: {1:.0f} - Worm Curl: {2:.2f}° - Last Increment: {3:.2f}".format(itr + 1, psi, curl * 180 / np.pi, incr * 180 / np.pi))
                            if abs(incr) < tol:
                                print("Converged! Iteration: {0:d} - Pressure: {1:.0f} - Worm Curl: {2:.2f}°".format(itr+1, psi, curl * 180/np.pi))
                                parameter_tuning.append({"c1": c1,
                                                         "c2": c2,
                                                         "c3": c3,
                                                         "config": conf,
                                                         "psi": psi,
                                                         "curl": curl * 180/np.pi,
                                                         "itr": itr + 1,
                                                         "incr": incr,
                                                         "converged": True})
                                break

                            if itr + 1 >= max_itr:
                                print("Iteration Limit! Iteration: {0:d} - Pressure: {1:.0f} - Worm Curl: {2:.2f}° - Last Increment: {3:.2f}".format(itr + 1, psi, curl * 180 / np.pi, incr * 180 / np.pi))
                                parameter_tuning.append({"c1": c1,
                                                         "c2": c2,
                                                         "c3": c3,
                                                         "config": conf,
                                                         "psi": psi,
                                                         "curl": curl * 180 / np.pi,
                                                         "itr": itr + 1,
                                                         "incr": incr,
                                                         "converged": False})
                                break

                            if abs(incr) > 5 * np.pi:
                                print("Diverging! Iteration: {0:d} - Pressure: {1:.0f} - Worm Curl: {2:.2f}°".format(itr+1, psi, curl * 180/np.pi))
                                parameter_tuning.append({"c1": c1,
                                                         "c2": c2,
                                                         "c3": c3,
                                                         "config": conf,
                                                         "psi": psi,
                                                         "curl": curl * 180 / np.pi,
                                                         "itr": itr + 1,
                                                         "incr": incr,
                                                         "converged": False})
                                num_div += 1
                                break

                            itr += 1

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

                        squared_err += (conf["curl"][pind] - curl * 180 / np.pi) ** 2
                squared_errors.append({"c1": c1,
                                       "c2": c2,
                                       "c3": c3,
                                       "Squared Error": squared_err,
                                       "Number of Divergence": num_div})
                print("Avg Error: {0:.2f}".format(np.power(squared_err/12, 1/2)))

        with open(r"C:\Users\tobia\PycharmProjects\MasterThesis\FEM_Analysis\hyperparameter.json", 'w') as f:
            json.dump(parameter_tuning, f)

        with open(r"C:\Users\tobia\PycharmProjects\MasterThesis\FEM_Analysis\SquaredErrors.json", 'w') as f:
            json.dump(squared_errors, f)

    searchpoint = goldensection()
    c1_idx = c1s.index(searchpoint["c1"])
    c2_idx = c2s.index(searchpoint["c2"])
    c3_idx = c3s.index(searchpoint["c3"])

    if c1_idx == 0:
        c1_lim = [c1_lim[0] - 0.191 * (c1_lim[1] - c1_lim[0]), c1s[c1_idx + 1]]
    elif c1_idx == len(c1s) - 1:
        c1_lim = [c1s[c1_idx - 1], c1_lim[1] + 0.191 * (c1_lim[1] - c1_lim[0])]
    else:
        c1_lim = [c1s[c1_idx - 1], c1s[c1_idx + 1]]
    if c2_idx == 0:
        c2_lim = [c2_lim[0] - 0.191 * (c2_lim[1] - c2_lim[0]), c2s[c2_idx + 1]]
    elif c2_idx == len(c2s) - 1:
        c2_lim = [c2s[c2_idx - 1], c2_lim[1] + 0.191 * (c2_lim[1] - c2_lim[0])]
    else:
        c2_lim = [c2s[c2_idx - 1], c2s[c2_idx + 1]]
    if c3_idx == 0:
        c3_lim = [c3_lim[0] - 0.191 * (c3_lim[1] - c3_lim[0]), c3s[c3_idx + 1]]
    elif c3_idx == len(c3s) - 1:
        c3_lim = [c3s[c3_idx - 1], c3_lim[1] + 0.191 * (c3_lim[1] - c3_lim[0])]
    else:
        c3_lim = [c3s[c3_idx - 1], c3s[c3_idx+1]]

    limits.append({"c1": c1_lim, "c2": c2_lim, "c3": c3_lim})

    with open(r"C:\Users\tobia\PycharmProjects\MasterThesis\FEM_Analysis\Optimization_Log.json", 'w') as f:
        json.dump(limits, f)
