# Import
import EPFLcolors
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

data1 = r"C:\Users\tobia\Uni\Skripten\Master-Thesis\06 FEM\Uniaxial Test Data\Dragon Skin 30\Sample_20240416_163125_1.csv"
data2 = r"C:\Users\tobia\Uni\Skripten\Master-Thesis\06 FEM\Uniaxial Test Data\Dragon Skin 30\Sample_20240416_163920_1.csv"
data3 = r"C:\Users\tobia\Uni\Skripten\Master-Thesis\06 FEM\Uniaxial Test Data\Dragon Skin 30\Sample_20240416_164853_1.csv"
data4 = r"C:\Users\tobia\Uni\Skripten\Master-Thesis\06 FEM\Uniaxial Test Data\Dragon Skin 30\Sample_20240416_165717_1.csv"

df1 = pd.read_csv(data1, sep=",")
df2 = pd.read_csv(data2, sep=",")
df3 = pd.read_csv(data3, sep=",")
df4 = pd.read_csv(data4, sep=",")

df1 = df1.drop("1", axis=1)
df2 = df2.drop("1", axis=1)
df3 = df3.drop("1", axis=1)
df4 = df4.drop("1", axis=1)

df1['Displacement'] = df1['Displacement'][1:-1].astype(float)
df1['Force'] = df1['Force'][1:-1].astype(float)
df2['Displacement'] = df2['Displacement'][1:-1].astype(float)
df2['Force'] = df2['Force'][1:-1].astype(float)
df3['Displacement'] = df3['Displacement'][1:-1].astype(float)
df3['Force'] = df3['Force'][1:-1].astype(float)
df4['Displacement'] = df4['Displacement'][1:-1].astype(float)
df4['Force'] = df4['Force'][1:-1].astype(float)

# Compute Young's modulus
strain = 1.9
df1_lin = df1[df1.Displacement.lt(strain*80)]
df2_lin = df2[df2.Displacement.lt(strain*80)]
df3_lin = df3[df3.Displacement.lt(strain*80)]
df4_lin = df4[df4.Displacement.lt(strain*80)]

x1 = np.array(df1_lin["Displacement"]).reshape(-1, 1)/80
y1 = np.array(df1_lin["Force"]).reshape(-1, 1)/100
x2 = np.array(df2_lin["Displacement"]).reshape(-1, 1)/80
y2 = np.array(df2_lin["Force"]).reshape(-1, 1)/100
x3 = np.array(df3_lin["Displacement"]).reshape(-1, 1)/80
y3 = np.array(df3_lin["Force"]).reshape(-1, 1)/100
x4 = np.array(df4_lin["Displacement"]).reshape(-1, 1)/80
y4 = np.array(df4_lin["Force"]).reshape(-1, 1)/100

x = np.concatenate((x1, x2, x3, x4), axis=None).reshape(-1, 1)
y = np.concatenate((y1, y2, y3, y4), axis=None).reshape(-1, 1)

regr = LinearRegression(fit_intercept=False)
regr.fit(x, y)
r2_score = regr.score(x, y)
print("Young's Modulus: {0:.4f}".format(regr.coef_[0][0]))
#print("Intercept: {0:.2f}".format(regr.intercept_[0]))
print("R-squared: {0:.5f}".format(r2_score))

fig, ax1 = plt.subplots()

n = 10

ax1.plot(df1["Displacement"][::n]/80, df1["Force"][::n]/100, color=EPFLcolors.colors[2])
ax1.plot(df2["Displacement"][::n]/80, df2["Force"][::n]/100, color=EPFLcolors.colors[2])
ax1.plot(df3["Displacement"][::n]/80, df3["Force"][::n]/100, color=EPFLcolors.colors[2])
ax1.plot(df4["Displacement"][::n]/80, df4["Force"][::n]/100, color=EPFLcolors.colors[2])

ax1.plot([strain, strain], [0, 1.1 * y.max()], 'k')
ax1.plot(x1, regr.predict(x1), color=EPFLcolors.colors[0])
#ax1.plot([0.3, 0.6, 0.6], regr.predict(np.array([0.3, 0.3, 0.6]).reshape(-1, 1)), color=EPFLcolors.colors[2])

ax1.set_xlabel("Strain [-]")
ax1.set_ylabel("Stress [N/mm^2]")

ax1.text(0.1, 0.9, "Young's Modulus: {0:.4f} N/mm^2\nR^2 Score: {1:.4f}".format(regr.coef_[0][0], r2_score))

plt.show()

#import tikzplotlib
#tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\DS30_Uniaxial_Test.tex")


# Sample plot
theta_max = 41.40 * np.pi/180
theta = np.linspace(0, theta_max, 100)

fig, ax1 = plt.subplots()

ax1.plot([-85, -85], [-10, 10], color='k')
ax1.plot([-85, -53.23], [10, 10], color='k')
ax1.plot(-40 - 20 * np.sin(theta), 25 - 20 * np.cos(theta), color='k')
ax1.plot([-40, 40], [5, 5], color='k')
ax1.plot(40 + 20 * np.sin(theta), 25 - 20 * np.cos(theta), color='k')
ax1.plot([53.23, 85], [10, 10], color='k')
ax1.plot([85, 85], [10, -10], color='k')
ax1.plot([-85, -53.23], [-10, -10], color='k')
ax1.plot(-40 - 20 * np.sin(theta), -25 + 20 * np.cos(theta), color='k')
ax1.plot([-40, 40], [-5, -5], color='k')
ax1.plot(40 + 20 * np.sin(theta), -25 + 20 * np.cos(theta), color='k')
ax1.plot([53.23, 85], [-10, -10], color='k')

# L_1
ax1.plot([-40, -40], [-5, -20], color='k', linewidth=1)
ax1.plot([40, 40], [-5, -20], color='k', linewidth=1)
ax1.annotate("", xy=(-40, -15), xytext=(40, -15), arrowprops=dict(arrowstyle="<|-|>", linewidth=1))
ax1.text(0, -22, "L_1", horizontalalignment='center')

# L_2
ax1.plot([-53.23, -53.23], [-10, -30], color='k', linewidth=1)
ax1.plot([53.23, 53.23], [-10, -30], color='k', linewidth=1)
ax1.annotate("", xy=(-53.23, -25), xytext=(53.23, -25), arrowprops=dict(arrowstyle="<|-|>", linewidth=1))
ax1.text(0, -32, "L_2", horizontalalignment='center')

# L_3
ax1.plot([-85, -85], [-10, -40], color='k', linewidth=1)
ax1.plot([85, 85], [-10, -40], color='k', linewidth=1)
ax1.annotate("", xy=(-85, -35), xytext=(85, -35), arrowprops=dict(arrowstyle="<|-|>", linewidth=1))
ax1.text(0, -42, "L_3", horizontalalignment='center')

# B_1
ax1.plot([40, 95], [5, 5], color='k', linewidth=1)
ax1.plot([40, 95], [-5, -5], color='k', linewidth=1)
ax1.annotate("", xy=(90, 5), xytext=(90, -5), arrowprops=dict(arrowstyle="<|-|>", linewidth=1))
ax1.text(95, 0, "B_1", verticalalignment='center')

# B_2
ax1.plot([40, 115], [5, 5], color='k', linewidth=1)
ax1.plot([40, 115], [-5, -5], color='k', linewidth=1)
ax1.annotate("", xy=(110, 5), xytext=(110, -5), arrowprops=dict(arrowstyle="<|-|>", linewidth=1))
ax1.text(115, 0, "B_2", verticalalignment='center')

# R
ax1.annotate("", xy=(-40 - 20 * np.sin(theta_max/2), 25 - 20 * np.cos((theta_max/2))), xytext=(-40, 25),
             arrowprops=dict(arrowstyle="-|>", linewidth=1))
ax1.text(-38, 27, "R", horizontalalignment='center')

ax1.axis("equal")
ax1.axis("off")

plt.show()

#import tikzplotlib
#tikzplotlib.save(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\02 Images\Self-Made\DS30_ISO_527-2_Specimen.tex")