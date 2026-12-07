"""
==========================================
3D voxel / volumetric plot with rgb colors
==========================================

Demonstrates using `.Axes3D.voxels` to visualize parts of a color space.
"""
from mpl_toolkits.mplot3d import Axes3D
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np


def midpoints(x):
    sl = ()
    for i in range(x.ndim):
        x = (x[sl + np.index_exp[:-1]] + x[sl + np.index_exp[1:]]) / 2.0
        sl += np.index_exp[:]
    return x

# prepare some coordinates, and attach rgb values to each
r, g, b = np.indices((17, 17, 17)) / 16.0
rc = midpoints(r)
gc = midpoints(g)
bc = midpoints(b)

# define a sphere about [0.5, 0.5, 0.5]
sphere = (rc - 0.5)**2 + (gc - 0.5)**2 + (bc - 0.5)**2 < 0.5**2

# combine the color components
colors = np.zeros(sphere.shape + (4,))
print(np.shape(colors))
colors[..., 0] = rc
colors[..., 1] = gc
colors[..., 2] = bc
colors[..., 3] = 0.9
# and plot everything
fig = plt.figure(figsize=(8,6), dpi=600)
ax = fig.add_subplot(projection='3d')
ax.voxels(r, g, b, sphere,
          facecolors=colors,
          edgecolors=np.clip(2*colors - 0.5, 0, 1),  # brighter
          linewidth=0.5)
ax.set(xlabel='r', ylabel='g', zlabel='b')

#新建区域ax1,用以额外绘制colorbar
#ref:https://matplotlib.org/examples/api/colorbar_only.html
#位置为figure的百分比,从figure 0%的位置开始绘制, 高是figure的80%
import matplotlib as mpl
left, bottom, width, height = 0.1, 0.1, 0.05, 0.8
#获得绘制的句柄
ax1 = fig.add_axes([left, bottom, width, height])
# Set the colormap and norm to correspond to the data for which
# the colorbar will be used.
cmapColorBar = mpl.cm.plasma 
#colormap与绘制voxel图保持一致
norm = mpl.colors.Normalize(vmin=0, vmax=1)
#色温colorbar的数值范围可选择实际xyz数组中的数值范围(其实不应该从0开始)
cb1 = mpl.colorbar.ColorbarBase(ax1, cmap=cmapColorBar,
                                norm=norm,
                                orientation='vertical')

cb1.set_label('Units')

plt.savefig('pythonVoxel/withCB.png')
plt.show()