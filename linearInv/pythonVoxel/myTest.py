import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D 
import numpy as np

def explode(data):
    if(len(data.shape)==3):
        size = np.array(data.shape)*2
        data_e = np.zeros(size - 1, dtype=data.dtype)
        data_e[::2, ::2, ::2] = data
    if(len(data.shape)==4):
        size = np.array(data.shape)
        size_e = (size[0]*2-1,size[1]*2-1,size[2]*2-1,size[3])
        data_e = np.zeros(size_e, dtype=data.dtype)
        data_e[::2, ::2, ::2, :] = data
    return data_e

# Create axis
axes = [3, 3, 3]

# Create Data
data = np.ones(axes, dtype=np.bool_)
# control colour 
colors = np.empty(axes + [4], dtype=np.float32)# 多一个颜色维度*4(r,g,b,t)
# control Transparency
alpha = 0.1
data[:,:,:]=True
data[1,1,1] =True
colors[:,:,:, 0:] =[0.,0, 1., alpha]
colors[1,1,1, 0:] =[1.,0, 0, alpha*3]
# Plot figure
fig = plt.figure(figsize=(8,6), dpi=600)
ax = fig.add_subplot(111, projection='3d')
ax.voxels(data, facecolors=colors, edgecolors='pink', shade=True)
# ax.view_init(100, 0)
ax.set(xlabel='X(m)', ylabel='Y(m)', zlabel='Z(m)')
plt.tight_layout()
plt.savefig('pythonVoxel/voexl_3d.png')
plt.show()

data2 = explode(data)
colors2 = explode(colors)
x, y, z = np.indices(np.array(data2.shape) + 1).astype(float) // 2
x[0::2, :, :] += 0.02
y[:, 0::2, :] += 0.02
z[:, :, 0::2] += 0.02
x[1::2, :, :] += 0.98
y[:, 1::2, :] += 0.98
z[:, :, 1::2] += 0.98
fig = plt.figure(figsize=(8,6), dpi=600)
ax = fig.add_subplot(111, projection='3d')
ax.voxels(x,y,z, data2, facecolors=colors2, edgecolors='pink', shade=True)
# ax.view_init(100, 0)
ax.set(xlabel='X(m)', ylabel='Y(m)', zlabel='Z(m)')


import matplotlib as mpl
left, bottom, width, height = 0.1, 0.1, 0.05, 0.8
#获得绘制的句柄
ax1 = fig.add_axes([left, bottom, width, height])
# Set the colormap and norm to correspond to the data for which
# the colorbar will be used.
cmapColorBar = mpl.cm.plasma 
print(cmapColorBar)
#colormap与绘制voxel图保持一致
norm = mpl.colors.Normalize(vmin=0, vmax=10)
#色温colorbar的数值范围可选择实际xyz数组中的数值范围(其实不应该从0开始)
cb1 = mpl.colorbar.ColorbarBase(ax1, cmap=cmapColorBar,
                                norm=norm,
                                orientation='vertical')

cb1.set_label('Units')


plt.tight_layout()
plt.savefig('pythonVoxel/voexl_3d_2.png')