import numpy as np
import matplotlib.pyplot as plt
import EPFLcolors

eps = 1.006 * 8.854 * 10**(-12)
l = 0.220
d = 0.001

gamma = np.linspace(0.001, 6*np.pi, 1000)

f = 10
C = 0.3 * 10**(-12)
R = 60

L = eps * (gamma * l) / (4 * np.pi**2) * (
    np.log(1 + (2 * np.pi**2 * l) / (gamma * d)) +
    1 / (2.3 + 1.6 * (gamma**2 * d) / (2 * np.pi * l) + 0.44 * ((gamma**2 * d) / (2 * np.pi * l))**2))
L_1 = eps * (gamma * l) / (4 * np.pi**2) * (
      np.log(1 + (2 * np.pi**2 * l) / (gamma * d)))

Xl = 2 * np.pi * f * L

Z = - Xl

plt.plot(gamma * 180/np.pi, L * 10**12, color=EPFLcolors.colors[0])
#plt.plot(gamma * 180/np.pi, L_1 * 10**12, color=EPFLcolors.colors[2])
#plt.plot(gamma * 180/np.pi, Z * 10**9, color=EPFLcolors.colors[0])
plt.xlabel("Cumulative curling angle [°]")
plt.ylabel("Self-inductance [pH]")
#plt.ylabel("Capacitive Reactance [nOhm]")

plt.show()

#import tikzplotlib
#tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\CurlingReactance.tex")

# RLC circuit

alpha = R / (2*L)
omega = 1/np.sqrt(L*C)

delta = alpha/omega

print(delta)
