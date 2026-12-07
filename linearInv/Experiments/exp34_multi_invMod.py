import sys,os
sys.path.append(".")
import time
import numpy as np
import myColor
from turtle import color
import module.moduleTunnel.lineEMI as homoEMI

saveDataName ='exp34Data/exp34Data.npz'
saveDataName = os.path.split(os.path.realpath(__file__))[0]+'/'+saveDataName

saveFigFile = 'exp34Data/exp34_InvMod.png'
saveFigFile = os.path.split(os.path.realpath(__file__))[0]+'/'+saveFigFile

file = np.load(saveDataName, allow_pickle=True)
betaArr = file['betaArr']
axArr = file['axArr']
ayArr = file['ayArr']
azArr = file['azArr']
# betaLogs = file['betaLogs']
# axLog = file['axLog']
# ayLog = file['ayLog']
# azLog = file['azLog']
saveBgIP = file['saveBgIP']
saveIP = file['saveIP']
saveIP = file['saveIP']
saveChiTrue = file['saveChiTrue']
invMod = file['invMod']
print(np.shape(invMod), np.shape(saveChiTrue))

xSize = np.size(invMod,2)
ySize = np.size(invMod,1)
zSize = np.size(invMod,0)
xCoord = np.linspace(-15, 15, xSize)

import matplotlib.pyplot as plt
import matplotlib.cm as cm
import matplotlib.colors as mcolors
import matplotlib as mpl
from matplotlib.colors import Normalize
###############################################################
fig = plt.figure(figsize=(8,8),dpi=600)
xplot = np.linspace(0, ySize-1, ySize)
yplot = np.linspace(0, zSize-1, zSize)
yGrid, xGrid=  np.meshgrid(yplot, xplot)
gridShape = (8, 8)
subFigLocList = []
subFigSpanList = []
plotSlices = []
sliceID = [40, 60, 40, 60]
plotSlices.append(np.real(saveChiTrue[:,:,sliceID[0]]))
plotSlices.append(np.real(saveChiTrue[:,:,sliceID[1]]))
plotSlices.append(np.real(invMod[:,:,sliceID[0]]))
plotSlices.append(np.real(invMod[:,:,sliceID[1]]))
FigName = ['(a)','(b)','(c)','(d)']
FigSubNameLoc = (-12, 27)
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
print(np.shape(vals))
acf1 = ax1.contourf(xGrid,yGrid, vals, levels=levelsN,cmap=cmap,)#图
clb =fig.colorbar(acf1, ax=ax1)
clb.ax.set_title(r'$\chi$ [SI]',fontdict={'fontsize': 10})
ax1.annotate(FigName[idFig], FigSubNameLoc, color='k',size=14,)
ax1.set_ylabel("Z(m)", labelpad = -1.)
ax1.set_xlabel("Y(m)", labelpad = -1.)
ax1.set_title(f"Slice at X={xCoord[sliceID[idFig]]}m")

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
clb.ax.set_title(r'$\chi$ [SI]',fontdict={'fontsize': 10})
ax1.annotate(FigName[idFig], FigSubNameLoc, color='k',size=14,)
ax1.set_ylabel("Z(m)", labelpad = -1.)
ax1.set_xlabel("Y(m)", labelpad = -1.)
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
acf1 = ax1.contourf(xGrid,yGrid, vals, levels=levelsN,cmap=cmap,)#图
clb =fig.colorbar(acf1, ax=ax1)
clb.ax.set_title(r'$\chi$ [SI]',fontdict={'fontsize': 10})
ax1.annotate(FigName[idFig], FigSubNameLoc, color='k',size=14,)
ax1.set_ylabel("Z(m)", labelpad = -1.)
ax1.set_xlabel("Y(m)", labelpad = -1.)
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
acf1 = ax1.contourf(xGrid,yGrid, vals, levels=levelsN,cmap=cmap,)#图
clb =fig.colorbar(acf1, ax=ax1)
clb.ax.set_title(r'$\chi$ [SI]',fontdict={'fontsize': 10})
ax1.annotate(FigName[idFig], FigSubNameLoc, color='k',size=14,)
ax1.set_ylabel("Z(m)", labelpad = -1.)
ax1.set_xlabel("Y(m)", labelpad = -1.)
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
acf1 = ax1.contourf(xGrid,yGrid, vals, levels=levelsN,cmap=cmap,)#图
clb =fig.colorbar(acf1, ax=ax1)
clb.ax.set_title(r'$\chi$ [SI]',fontdict={'fontsize': 10})
ax1.annotate(FigName[idFig], FigSubNameLoc, color='k',size=14,)
ax1.set_ylabel("Z(m)", labelpad = -1.)
ax1.set_xlabel("Y(m)", labelpad = -1.)
ax1.set_title(f"Slice at X={xCoord[sliceID[idFig]]}m")
##############################################################

plt.savefig(saveFigFile, bbox_inches = 'tight')
plt.show()