import matplotlib.cm as cm
import matplotlib.colors as mcolors
import matplotlib as mpl
from mpl_toolkits.mplot3d import Axes3D 
import matplotlib.pyplot as plt 
import time
def plotVoxelModel(fileName, x,y,z,fill, colors, maxValue, minValue):
    t1 = time.time()
    fig = plt.figure(figsize=(8,6), dpi= 600)
    ax = fig.add_subplot(projection='3d')
    #mappable 图句柄
    mappable1 = ax.voxels(x,y,z,fill, facecolors=colors, edgecolors='pink',linewidth=0.1, shade=True) #edgecolor=None
    ax.set(xlabel='X', ylabel='Y', zlabel='Z')
    ax.invert_zaxis()
    # plt.tight_layout()
    plt.title(r"$inverse model$")
    #colormap
    import matplotlib.cm as cm
    import matplotlib.colors as mcolors
    import matplotlib as mpl
    cmapColorBar = cm.RdBu_r
    # norm = mpl.colors.Normalize(vmin=minValue, vmax=maxValue)
    norm = mcolors.TwoSlopeNorm(vmin=minValue, vcenter=0.5*(maxValue+minValue), vmax=maxValue)
    left, bottom, width, height = 0.1, 0.2, 0.05, 0.6 #location
    ax1 = fig.add_axes([left, bottom, width, height])
    cb1 = mpl.colorbar.ColorbarBase(ax1, cmap=cmapColorBar,
                                    norm=norm,
                                    orientation='vertical',ticklocation='left')
    cb1.set_label(r"$\chi$")
    plt.savefig(fileName)
    t2 = time.time()
    print('绘制模型耗时: %.4f s' % ((t2-t1)))