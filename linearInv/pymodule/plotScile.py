from mpl_toolkits.mplot3d import Axes3D
import numpy as np
import matplotlib.pyplot as plt
# def plotScile(X,Y,Z):
fig = plt.figure(figsize=(8,6), dpi=600)

ax = fig.add_subplot(projection='3d')

x = np.linspace(0, 1, 100)

X, Y = np.meshgrid(x, x)

Z = np.sin(10*X)*np.sin(10*Y)

levels = np.linspace(0, 1, 16)



ax.contourf(Y, Z, X, zdir='y', offset = 0.5, alpha = 1.)

ax.contourf(Z, X, Y, zdir='x',  offset = 0.5, alpha = 1.)

ax.contourf(X, Y, Z, zdir='z', offset = 0.5, alpha = 1.0)
# ax.plot_surface(Z, X, Y, zdir='x',  offset = 0.5, alpha = 0.5)
# ax.legend()

ax.set_xlim3d(0, 1)

ax.set_ylim3d(0, 1)

ax.set_zlim3d(0, 1)


plt.savefig("plotScile.png")
plt.show()