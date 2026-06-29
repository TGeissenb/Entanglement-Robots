import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

import EPFLcolors

R = 3
d = 1.5
r = 1
theta = np.arange(0, 2*np.pi+0.1, 0.1)

X = np.cos(theta) * R - d
Y = np.sin(theta) * R

x = np.cos(theta) * r
y = np.sin(theta) * r

plt.plot(X, Y, 'k')
plt.fill(X, Y, facecolor=EPFLcolors.colors[0], alpha=0.2)
plt.plot(x, y, 'k')
plt.fill(x, y, "w")

# A coordinate frame defined by its origin & unit vectors
origin1 = np.array([0, 0])
xhat1 = np.array([1.1, 0])
yhat1 = np.array([0, 1.1])

# Plotting 2 unit vectors
plt.arrow(*origin1, *xhat1, head_width=0.05, color='k')
plt.arrow(*origin1, *yhat1, head_width=0.05, color='k')

# A coordinate frame defined by its origin & unit vectors
origin2 = np.array([-d, 0])
xhat2 = np.array([1.1, 0])
yhat2 = np.array([0, 1.1])
plt.text(origin1[0] + xhat1[0] + 0.2, origin1[1], "x", horizontalalignment='center',
         verticalalignment='center')
plt.text(origin1[0], origin1[1] + yhat1[1] + 0.3, "y", horizontalalignment='center',
         verticalalignment='center')

# Plotting 2 unit vectors
plt.arrow(*origin2, *xhat2, head_width=0.05, color='k')
plt.arrow(*origin2, *yhat2, head_width=0.05, color='k')
plt.text(origin2[0] + xhat2[0] + 0.2, origin2[1], "x'", horizontalalignment='center',
         verticalalignment='center')
plt.text(origin2[0], origin2[1] + yhat2[1] + 0.3, "y'", horizontalalignment='center',
         verticalalignment='center')


plt.plot([origin1[0], origin1[0]], [origin1[1], origin1[1]-0.8], color='k', linewidth=1)
plt.plot([origin2[0], origin2[0]], [origin2[1], origin2[1]-0.8], color='k', linewidth=1)
plt.arrow(origin1[0], origin1[1]-0.7, origin2[0]-origin1[0]+0.1, 0, head_width=0.05, color='k', linewidth=1)
plt.arrow(origin2[0], origin2[1]-0.7, origin1[0]-origin2[0]-0.1, 0, head_width=0.05, color='k', linewidth=1)
plt.text((origin1[0] + origin2[0])/2, origin1[1]-0.8, "d", horizontalalignment='center',
         verticalalignment='top')

plt.arrow(origin2[0], origin2[1], np.cos(2.5)*(R-0.1), np.sin(2.5)*(R-0.1), head_width=0.05, color='k', linewidth=1)
plt.text(origin2[0] + np.cos(2.5)*0.7*R, origin2[1] + np.sin(2.5)*0.7*R-0.3, "$R_o$", horizontalalignment='center',
         verticalalignment='top')

plt.arrow(origin1[0], origin1[1], np.cos(5.5)*(r-0.1), np.sin(5.5)*(r-0.1), head_width=0.05, color='k', linewidth=1)
plt.text(origin1[0] + np.cos(5.5)*0.5*r-0.1, origin1[1] + np.sin(5.5)*0.5*r-0., "$R_i$", horizontalalignment='center',
         verticalalignment='top')

plt.arrow(origin1[0], origin1[1], np.cos(1.8)*(R-0.1)-d, np.sin(1.8)*(R-0.1), head_width=0.05, color=EPFLcolors.colors[1], linewidth=1)
plt.arrow(origin2[0], origin2[1], np.cos(1.8)*(R-0.1), np.sin(1.8)*(R-0.1), head_width=0.05, color=EPFLcolors.colors[1], linewidth=1)
plt.text(origin2[0] + np.cos(1.8)*(R+0.3), origin2[1] + np.sin(1.8)*(R+0.3), "P", horizontalalignment='center',
         verticalalignment='top', color=EPFLcolors.colors[1])

plt.plot(origin1[0] + np.cos(theta[0:23]) * 0.4, origin1[1] + np.sin(theta[0:23]) * 0.4, color=EPFLcolors.colors[1], linewidth=1)
plt.arrow(origin1[0] + np.cos(theta[20]) * 0.4, origin1[1] + np.sin(theta[20]) * 0.4, -np.sin(theta[23]) * 0.01, np.cos(theta[23]) * 0.01, head_width=0.05, color=EPFLcolors.colors[1], linewidth=1)

plt.plot(origin2[0] + np.cos(theta[0:18]) * 0.4, origin2[1] + np.sin(theta[0:18]) * 0.4, color=EPFLcolors.colors[1], linewidth=1)
plt.arrow(origin2[0] + np.cos(theta[16]) * 0.4, origin2[1] + np.sin(theta[16]) * 0.4, -np.sin(theta[18]) * 0.01, np.cos(theta[18]) * 0.01, head_width=0.05, color=EPFLcolors.colors[1], linewidth=1)

plt.text(origin2[0] + np.cos(theta[6]) * 0.2, origin2[1] + np.sin(theta[6]) * 0.2, r"$\phi$", horizontalalignment='center',
         verticalalignment='center', color=EPFLcolors.colors[1])

plt.text(origin1[0] + np.cos(theta[6]) * 0.2, origin1[1] + np.sin(theta[6]) * 0.2, r"$\theta$", horizontalalignment='center',
         verticalalignment='center', color=EPFLcolors.colors[1])


plt.axis("equal")
plt.axis("off")

plt.show()

#import tikzplotlib
#tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\Worm_CrossSection.tex")

gamma = np.linspace(0, 2*np.pi/5, 1000)
r_center = 5
d = 0.5

x = r_center * np.cos(gamma)
y = r_center * np.sin(gamma)

plt.plot(x, y, color=EPFLcolors.colors[0])
plt.plot((r_center - d*3/4) * np.cos(gamma), (r_center - d*3/4) * np.sin(gamma), color=EPFLcolors.colors[2])
plt.plot((r_center + d*1/4) * np.cos(gamma), (r_center + d*1/4) * np.sin(gamma), color=EPFLcolors.colors[2])
plt.plot([(r_center - d*3/4) * np.cos(gamma[-1]), (r_center + d*1/4) * np.cos(gamma[-1])],
         [(r_center - d*3/4) * np.sin(gamma[-1]), (r_center + d*1/4) * np.sin(gamma[-1])], color=EPFLcolors.colors[2])

# A coordinate frame defined by its origin & unit vectors
origin1 = np.array([0, 0])
xhat1 = np.array([1.1, 0])
yhat1 = np.array([0, 1.1])

# Plotting 2 unit vectors
plt.arrow(*origin1, *xhat1, head_width=0.05, color='k')
plt.arrow(*origin1, *yhat1, head_width=0.05, color='k')
plt.text(origin1[0] + xhat1[0] + 0.2, origin1[1], "x", horizontalalignment='center',
         verticalalignment='center')
plt.text(origin1[0], origin1[1] + yhat1[1] + 0.3, "y", horizontalalignment='center',
         verticalalignment='center')

# Radius vector
plt.arrow(origin1[0], origin1[1], 0.98*x[180], 0.98*y[180], head_width=0.05, color='k', linewidth=1)

plt.text(origin1[0] + np.cos(gamma[180]) * 0.4*r_center + 0.1, origin1[1] + np.sin(gamma[180]) * 0.4*r_center - 0.2, "R_center",
         horizontalalignment='center', verticalalignment='center', color='k')

# Thickness vector
plt.arrow(x[420], y[420], 0.8*(origin1[0] - np.cos(gamma[420]) * d*3/4),
          0.8*(origin1[1] - np.sin(gamma[420] * d*3/4)), head_width=0.05, color='k', linewidth=1)

plt.text(0.87*x[420], 0.87*y[420], r"t($\theta$)",
         horizontalalignment='center', verticalalignment='center', color='k')

# Angle vector
plt.plot(origin1[0] + np.cos(gamma), origin1[1] + np.sin(gamma), color='k', linewidth=1)
plt.plot([origin1[0], x[-1]], [origin1[1], y[-1]], color='k', linewidth=1)
plt.arrow(origin1[0] + np.cos(gamma[-60]), origin1[1] + np.sin(gamma[-60]),
          -np.sin(gamma[-60]) * 0.01, np.cos(gamma[-60]) * 0.01,
          head_width=0.05, color='k', linewidth=1)
plt.text(0.5*np.cos(gamma[500]), 0.5*np.cos(gamma[500]), "a",
         horizontalalignment='center', verticalalignment='center', color='k')


plt.axis("equal")
plt.axis("off")
plt.legend(["Air channel", "Worm robot contour"])
plt.show()

#import tikzplotlib
#tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\Worm_Curvature.tex")
