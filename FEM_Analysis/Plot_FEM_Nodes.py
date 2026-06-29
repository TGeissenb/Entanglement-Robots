import numpy as np
import matplotlib.pyplot as plt

file1 = open('Worm_v4_D6mm_Segment1-25-FEMMeshGmsh.inp', 'r')
Lines = file1.readlines()

nodes = []

write_command = False

for line in Lines:
    if line == "\n":
        write_command = False

    if write_command:
        node = line.split(', ')
        for i in range(len(node)):
            node[i] = float(node[i].replace("\n", ""))
        nodes.append(node)

    if "*Node" in line:
        write_command = True

nodes = np.array(nodes)
print(nodes)

fig = plt.figure(figsize=(12, 7))
ax = fig.add_subplot(projection='3d')

ax.scatter(nodes[:, 1], nodes[:, 2], nodes[:, 3])
ax.axis('off')
plt.show()
