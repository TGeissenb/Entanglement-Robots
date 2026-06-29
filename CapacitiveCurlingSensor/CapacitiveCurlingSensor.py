import matplotlib.pyplot as plt
import numpy as np

L = 1 * 10**(-12)
C = 0.3 * 10**(-9)
R = 1000000

V0 = 5

t = np.linspace(0, 0.001, 1000000)

# LCR
c1 = -C*V0/(1 + (-1/2 * R/C + np.sqrt(R**2 - 4*L/C)) / (-1/2 * R/C - np.sqrt(R**2 - 4*L/C)))
c2 = -C*V0/(1 + (-1/2 * R/C - np.sqrt(R**2 - 4*L/C)) / (-1/2 * R/C + np.sqrt(R**2 - 4*L/C)))
q1 = (c1 * np.exp((-1/2 * R/C + np.sqrt(R**2 - 4*L/C)) * t) +
      c2 * np.exp((-1/2 * R/C - np.sqrt(R**2 - 4*L/C)) * t) + C*V0)

# RC
q2 = -C*V0 * np.exp(-1/(R*C) * t) + C*V0

plt.plot(t*1000, q1/C)
plt.plot(t*1000, q2/C)
plt.xlabel("Time [ms]")
plt.ylabel("V_C [V]")
plt.show()
