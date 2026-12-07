import sys, os
sys.path.append(".") 
import time
import numpy as np
import myColor
from tkinter import Scale
import matplotlib.cm as cm
import matplotlib.colors as mcolors
import myColor as mc
import matplotlib.pyplot as plt
import matplotlib
plt.rc('font', family='Times New Roman')

saveDataName ='outData/data_noise.npz'
saveDataName = os.path.split(os.path.realpath(__file__))[0]+'/'+saveDataName
# saveIPSlices = 'outData/dataInv.png'
# saveIPSlices = os.path.split(os.path.realpath(__file__))[0]+'/'+saveIPSlices
saveInvSlices = 'outData/dataInv_revised.png'
saveInvSlices = os.path.split(os.path.realpath(__file__))[0]+'/'+saveInvSlices

file = np.load(saveDataName, allow_pickle=True)

sysData = file['saveIP']
bgData = file['saveBgIP']
trueChi = file['saveChiTrue']-0.1
invChi = file['invMod']
noiseChi =file['noiseChi']
trueChi =trueChi+noiseChi
xCoord=file['xCoord']
yCoord=file['yCoord']
zCoord=file['zCoord']
xplot = 0.5*yCoord[0:-1]+0.5*yCoord[1:]
yplot = 0.5*zCoord[0:-1]+0.5*zCoord[1:]
recTangleY_a = [4.25, 5.75, 5.75, 4.25, 4.25]
recTangleX_a = [3.0, 3.0, 4.5, 4.5, 3.0]
recTangleY_b = [0.5, 2.0, 2.0, 0.5, 0.5]
recTangleX_b = [-.75, -.75, .75, .75, -.75]
recTangleY_T = [-1.8+5, -1.8+5, 1.8+5, 1.8+5, -1.8+5]
recTangleX_T = [-1.8, 1.8, 1.8, -1.8, -1.8]
########################################################

import matplotlib.pyplot as plt
import matplotlib.cm as cm
import matplotlib.colors as mcolors
import matplotlib as mpl
from matplotlib.colors import Normalize
###############################################################
fig = plt.figure(figsize=(7,7),dpi=600)
yGrid, xGrid=  np.meshgrid(yplot, xplot)
gridShape = (8, 8)
subFigLocList = []
subFigSpanList = []
plotSlices = []
sliceID = [65, 85, 65, 85]
plotSlices.append(np.real(trueChi[:,:,sliceID[0]]).T)
plotSlices.append(np.real(trueChi[:,:,sliceID[1]]).T)
plotSlices.append(np.real(invChi[:,:,sliceID[0]]).T)
plotSlices.append(np.real(invChi[:,:,sliceID[1]]).T)
FigName = ['(c)','(d)','(e)','(f)']
FigSubNameLoc = (-8, -2.2)
for idRow in range(2):
    for idCol in range(2):
        subFigLocList.append((idRow*4, idCol*4))
        subFigSpanList.append([3,3])
levelsN = 100
##############################################################
idFig=0
ax1 = plt.subplot2grid(shape=gridShape, loc= subFigLocList[idFig], 
                        rowspan=subFigSpanList[idFig][0], 
                        colspan=subFigSpanList[idFig][1], )
vals = plotSlices[idFig]
cmap = cm.get_cmap('RdBu_r',levelsN)
newCmap = cmap(np.linspace(0,1,256))#色标分片
cmap = mcolors.ListedColormap(newCmap[10:240])#截取(去掉太红太蓝的)
acf1 = ax1.contourf(xGrid,yGrid, vals, levels=levelsN,cmap=cmap,)#图
clb =fig.colorbar(acf1, ax=ax1)
ax1.plot(recTangleX_T, recTangleY_T, '-', c=mc.Mycolor(255, 195, 0).hex, linewidth=2.0)
clb.ax.set_title(r'$\chi$ [SI]',fontdict={'fontsize': 13})
ax1.annotate(FigName[idFig], FigSubNameLoc, color='k',size=16,)
ax1.set_ylabel("Z(m)", labelpad = -1., size=12,)
ax1.invert_yaxis()
ax1.set_xlabel("Y(m)", labelpad = -1., size=12,)
ax1.set_title(f"Slice at X={xCoord[sliceID[idFig]]}m")
##############################################################
idFig+=1
ax1 = plt.subplot2grid(shape=gridShape, loc= subFigLocList[idFig], 
                        rowspan=subFigSpanList[idFig][0], 
                        colspan=subFigSpanList[idFig][1], )
vals = plotSlices[idFig]
cmap = cm.get_cmap('RdBu_r',levelsN)
newCmap = cmap(np.linspace(0,1,256))#色标分片
cmap = mcolors.ListedColormap(newCmap[10:240])#截取(去掉太红太蓝的)
ax1.plot(recTangleX_T, recTangleY_T, '-', c=mc.Mycolor(255, 195, 0).hex, linewidth=2.0)
acf1 = ax1.contourf(xGrid,yGrid, vals, levels=levelsN,cmap=cmap,)#图
clb =fig.colorbar(acf1, ax=ax1)
clb.ax.set_title(r'$\chi$ [SI]',fontdict={'fontsize': 13})
ax1.annotate(FigName[idFig], FigSubNameLoc, color='k',size=16,)
ax1.set_ylabel("Z(m)", labelpad = -1., size=12,)
ax1.invert_yaxis()
ax1.set_xlabel("Y(m)", labelpad = -1., size=12,)
ax1.set_title(f"Slice at X={xCoord[sliceID[idFig]]}m")
##############################################################
idFig+=1
ax1 = plt.subplot2grid(shape=gridShape, loc= subFigLocList[idFig], 
                        rowspan=subFigSpanList[idFig][0], 
                        colspan=subFigSpanList[idFig][1], )
vals = plotSlices[idFig]
cmap = cm.get_cmap('RdBu_r',levelsN)
newCmap = cmap(np.linspace(0,1,256))#色标分片
cmap = mcolors.ListedColormap(newCmap[10:240])#截取(去掉太红太蓝的)
ax1.plot(recTangleX_T, recTangleY_T, '-', c=mc.Mycolor(255, 195, 0).hex, linewidth=2.0)
ax1.plot(recTangleX_a, recTangleY_a, '-', c='k', linewidth=2.0)
ax1.plot(recTangleX_b, recTangleY_b, '-', c='k', linewidth=2.0)
acf1 = ax1.contourf(xGrid,yGrid, vals, levels=levelsN,cmap=cmap,)#图
clb =fig.colorbar(acf1, ax=ax1)
clb.ax.set_title(r'$\chi$ [SI]',fontdict={'fontsize': 13})
ax1.annotate(FigName[idFig], FigSubNameLoc, color='k',size=16,)
ax1.set_ylabel("Z(m)", labelpad = -1., size=12,)
ax1.invert_yaxis()
ax1.set_xlabel("Y(m)", labelpad = -1., size=12,)
ax1.set_title(f"Slice at X={xCoord[sliceID[idFig]]}m")
##############################################################
idFig+=1
ax1 = plt.subplot2grid(shape=gridShape, loc= subFigLocList[idFig], 
                        rowspan=subFigSpanList[idFig][0], 
                        colspan=subFigSpanList[idFig][1], )
vals = plotSlices[idFig]
cmap = cm.get_cmap('RdBu_r',levelsN)
newCmap = cmap(np.linspace(0,1,256))#色标分片
cmap = mcolors.ListedColormap(newCmap[10:240])#截取(去掉太红太蓝的)
ax1.plot(recTangleX_T, recTangleY_T, '-', c=mc.Mycolor(255, 195, 0).hex, linewidth=2.0)
ax1.plot(recTangleX_a, recTangleY_a, '-', c='k', linewidth=2.0)
ax1.plot(recTangleX_b, recTangleY_b, '-', c='k', linewidth=2.0)

acf1 = ax1.contourf(xGrid,yGrid, vals, levels=levelsN,cmap=cmap,)#图
clb =fig.colorbar(acf1, ax=ax1)
clb.ax.set_title(r'$\chi$ [SI]',fontdict={'fontsize': 13})
ax1.annotate(FigName[idFig], FigSubNameLoc, color='k',size=16,)
ax1.set_ylabel("Z(m)", labelpad = -1., size=12,)
ax1.invert_yaxis()
ax1.set_xlabel("Y(m)", labelpad = -1., size=12,)
ax1.set_title(f"Slice at X={xCoord[sliceID[idFig]]}m")
##############################################################

plt.savefig(saveInvSlices, bbox_inches = 'tight')
plt.show()