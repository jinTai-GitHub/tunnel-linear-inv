import sys, os
sys.path.append(".") 
import time
import numpy as np
import myColor
from tkinter import Scale
import matplotlib.cm as cm
import matplotlib.colors as mcolors
import matplotlib.pyplot as plt
import matplotlib
plt.rc('font', family='Times New Roman')

saveDataName ='outData/data_noise.npz'
saveDataName = os.path.split(os.path.realpath(__file__))[0]+'/'+saveDataName
saveFigFile = 'outData/IPslices_revised.png'
saveFigFile = os.path.split(os.path.realpath(__file__))[0]+'/'+saveFigFile
# saveInvSlices = 'outData/dataInv.png'
# saveInvSlices = os.path.split(os.path.realpath(__file__))[0]+'/'+saveInvSlices

file = np.load(saveDataName, allow_pickle=True)

sysData = file['saveIP']
bgData = file['saveBgIP']
trueChi = file['saveChiTrue']-0.1
invChi = file['invMod']
predData = file['predIP']
noiseIP=file['noiseIP'],
lineNum = 40
sideLNum =int(lineNum/4)
plotDataList=[]
#trueData
print(f"{np.shape(sysData)},{np.shape(bgData)}, {np.shape(noiseIP)} ")
forData = sysData-bgData+noiseIP[0]
for idx in range(4):
    tempData = forData[idx::4,:]*1e6
    # print(np.shape(tempData))
    addData = np.zeros(np.shape(tempData))
    addData[0:sideLNum,:]=np.real(tempData[0:sideLNum,:])
    addData[sideLNum:sideLNum*2,:]=np.real(tempData[sideLNum*3:sideLNum*4,:])
    addData[sideLNum*2:sideLNum*3,:]= np.real(tempData[sideLNum*2-1:sideLNum-1:-1,:])
    addData[sideLNum*3:sideLNum*4,:]= np.real(tempData[sideLNum*3-1:sideLNum*2-1:-1,:])
    plotDataList.append(addData.T)
    print(np.max(addData.T))
#predData
for idx in range(4):
    tempData = predData[idx::4,:]*1e6
    # print(np.shape(tempData))
    addData = np.zeros(np.shape(tempData))
    addData[0:sideLNum,:]=np.real(tempData[0:sideLNum,:])
    addData[sideLNum:sideLNum*2,:]=np.real(tempData[sideLNum*3:sideLNum*4,:])
    addData[sideLNum*2:sideLNum*3,:]= np.real(tempData[sideLNum*2-1:sideLNum-1:-1,:])
    addData[sideLNum*3:sideLNum*4,:]= np.real(tempData[sideLNum*3-1:sideLNum*2-1:-1,:])
    plotDataList.append(addData.T)
########################################################
from turtle import color
import module.moduleTunnel.lineEMI as homoEMI
#网格参数
xSize = 151 #xSize 个单元
ySize = 60 #ySize 个单元
zSize = 60 #xSize 个单元
# 间隔 0.1m
xCoord = np.linspace(-15, 15, xSize) # 
yCoord = np.linspace(-15, 15, (ySize+1))
zCoord = np.linspace(-10, 20, (zSize+1))

zCoord2 = np.logspace(np.log10(10),np.log10(15),11)
zCoord1 = np.linspace(0, 10, 41)
zCoord = np.concatenate((-1*zCoord2[1:][::-1]+10, zCoord1, zCoord2[1:]))

yCoord1 = np.linspace(-5, 5, 41)
yCoord2 = np.logspace(np.log10(5),np.log10(10),11)
yCoord = np.concatenate((-1*yCoord2[1:][::-1], yCoord1, yCoord2[1:]))
########################################################

import matplotlib.pyplot as plt
import matplotlib.cm as cm
import matplotlib.colors as mcolors
import matplotlib as mpl
from matplotlib.colors import Normalize
########################################################
###plot
########################################################
levelsN= 100
lNumber = np.arange(lineNum)
lPlotGrid, xPlotGrid= np.meshgrid(lNumber, xCoord)
# norm = matplotlib.colors.Normalize(vmin=-3000, vmax=3000)
levels =20
boxPara={'facecolor': '#000000', #填充色
            'edgecolor':'b',#外框色
            'alpha': 0, #框透明度
            'pad': 2,#本文与框周围距离 
            }

fig = plt.figure(figsize=(13,6),dpi=600)
gridShape = (8, 16)
subFigLocList = []
subFigSpanList = []
FigName = ['(a) HCP1.0','(b) PERPx1.1','(c) HCP2.0','(d) PERPx2.1',
           '(e) HCP1.0','(f) PERPx1.1','(g) HCP2.0', '(h) PERPx2.1']
titles=['Observed IP','Observed IP','Observed IP','Observed IP',
        'Reconstruced IP','Reconstruced IP','Reconstruced IP','Reconstruced IP']
FigSubNameLoc = (-14, 34.5)
for idRow in range(2):
    for idCol in range(4):
        subFigLocList.append((idRow*4, idCol*4))
        subFigSpanList.append([3,3])
#===========================================
#figure 0
#===========================================
idFig=0
ax1 = plt.subplot2grid(shape=gridShape, loc= subFigLocList[idFig], 
                        rowspan=subFigSpanList[idFig][0], 
                        colspan=subFigSpanList[idFig][1], )
vals = plotDataList[idFig]
cmap = cm.get_cmap('RdBu_r',levelsN)
newCmap = cmap(np.linspace(0,1,256))#色标分片
cmap = mcolors.ListedColormap(newCmap[10:240])#截取(去掉太红太蓝的)
acf1 = ax1.contourf(xPlotGrid,lPlotGrid, vals, levels=levelsN,cmap=cmap,)#图
clb =fig.colorbar(acf1, ax=ax1)
clb.ax.set_title('          IP(ppm)',fontdict={'fontsize': 10})
ax1.annotate(FigName[idFig], FigSubNameLoc, color='k',size=14,)
ax1.set_ylabel("lineNumber", labelpad = -1.,size=12,)
ax1.set_xlabel("X(m)", labelpad = -1.,size=12,)
ax1.set_title(titles[idFig])
#===========================================
#figure 1
#===========================================
idFig+=1
ax1 = plt.subplot2grid(shape=gridShape, loc= subFigLocList[idFig], 
                        rowspan=subFigSpanList[idFig][0], 
                        colspan=subFigSpanList[idFig][1], )
vals = plotDataList[idFig]
acf1 = ax1.contourf(xPlotGrid,lPlotGrid, vals, levels=levelsN,cmap=cmap,)#图
clb =fig.colorbar(acf1, ax=ax1)
clb.ax.set_title('          IP(ppm)',fontdict={'fontsize': 10})
ax1.set_ylabel("lineNumber", labelpad = -1.,size=12,)
ax1.set_xlabel("X(m)", labelpad = -1.,size=12,)
ax1.set_title(titles[idFig])
ax1.annotate(FigName[idFig], FigSubNameLoc, color='k',size=14,)#===========================================
#figure 2
#===========================================
idFig+=1
ax1 = plt.subplot2grid(shape=gridShape, loc= subFigLocList[idFig], 
                        rowspan=subFigSpanList[idFig][0], 
                        colspan=subFigSpanList[idFig][1], )
vals = plotDataList[idFig]
acf1 = ax1.contourf(xPlotGrid,lPlotGrid, vals, levels=levelsN, cmap=cmap,)#图
clb =fig.colorbar(acf1, ax=ax1)
clb.ax.set_title('          IP(ppm)',fontdict={'fontsize': 10})
ax1.set_ylabel("lineNumber", labelpad = -1.,size=12,)
ax1.set_xlabel("X(m)", labelpad = -1.,size=12,)
ax1.set_title(titles[idFig])
ax1.annotate(FigName[idFig], FigSubNameLoc, color='k',size=14,)#===========================================
#figure 3
#===========================================
idFig+=1
ax1 = plt.subplot2grid(shape=gridShape, loc= subFigLocList[idFig], 
                        rowspan=subFigSpanList[idFig][0], 
                        colspan=subFigSpanList[idFig][1], )
vals = plotDataList[idFig]
acf1 = ax1.contourf(xPlotGrid,lPlotGrid, vals, levels=levelsN,cmap=cmap,)#图
clb =fig.colorbar(acf1, ax=ax1)
clb.ax.set_title('          IP(ppm)',fontdict={'fontsize': 10})
ax1.set_ylabel("lineNumber", labelpad = -1.,size=12,)
ax1.set_xlabel("X(m)", labelpad = -1.,size=12,)
ax1.set_title(titles[idFig])
ax1.annotate(FigName[idFig], FigSubNameLoc, color='k',size=14,)#===========================================
#figure 4
#===========================================
idFig+=1
ax1 = plt.subplot2grid(shape=gridShape, loc= subFigLocList[idFig], 
                        rowspan=subFigSpanList[idFig][0], 
                        colspan=subFigSpanList[idFig][1], )
vals = plotDataList[idFig]
cmap = cm.get_cmap('RdBu_r',levelsN)
newCmap = cmap(np.linspace(0,1,256))#色标分片
cmap = mcolors.ListedColormap(newCmap[10:240])#截取(去掉太红太蓝的)
acf1 = ax1.contourf(xPlotGrid,lPlotGrid, vals, levels=levelsN,cmap=cmap,)#图
clb =fig.colorbar(acf1, ax=ax1)
clb.ax.set_title('          IP(ppm)',fontdict={'fontsize': 10})
ax1.set_ylabel("lineNumber", labelpad = -1.,size=12,)
ax1.set_xlabel("X(m)", labelpad = -1.,size=12,)
ax1.set_title(titles[idFig])
ax1.annotate(FigName[idFig], FigSubNameLoc, color='k',size=14,)#===========================================
#figure 5
#===========================================
idFig+=1
ax1 = plt.subplot2grid(shape=gridShape, loc= subFigLocList[idFig], 
                        rowspan=subFigSpanList[idFig][0], 
                        colspan=subFigSpanList[idFig][1], )
vals = plotDataList[idFig]
acf1 = ax1.contourf(xPlotGrid,lPlotGrid, vals, levels=levelsN,cmap=cmap,)#图
clb =fig.colorbar(acf1, ax=ax1)
clb.ax.set_title('          IP(ppm)',fontdict={'fontsize': 10})
ax1.set_ylabel("lineNumber", labelpad = -1.,size=12,)
ax1.set_xlabel("X(m)", labelpad = -1.,size=12,)
ax1.set_title(titles[idFig])
ax1.annotate(FigName[idFig], FigSubNameLoc, color='k',size=14,)#===========================================
#figure 6
#===========================================
idFig+=1
ax1 = plt.subplot2grid(shape=gridShape, loc= subFigLocList[idFig], 
                        rowspan=subFigSpanList[idFig][0], 
                        colspan=subFigSpanList[idFig][1], )
vals = plotDataList[idFig]
acf1 = ax1.contourf(xPlotGrid,lPlotGrid, vals, levels=levelsN, cmap=cmap,)#图
clb =fig.colorbar(acf1, ax=ax1)
clb.ax.set_title('          IP(ppm)',fontdict={'fontsize': 10})
ax1.set_ylabel("lineNumber", labelpad = -1.,size=12,)
ax1.set_xlabel("X(m)", labelpad = -1.,size=12,)
ax1.set_title(titles[idFig])
ax1.annotate(FigName[idFig], FigSubNameLoc, color='k',size=14,)#===========================================
#figure 7
#===========================================
idFig+=1
ax1 = plt.subplot2grid(shape=gridShape, loc= subFigLocList[idFig], 
                        rowspan=subFigSpanList[idFig][0], 
                        colspan=subFigSpanList[idFig][1], )
vals = plotDataList[idFig]
acf1 = ax1.contourf(xPlotGrid,lPlotGrid, vals, levels=levelsN,cmap=cmap,)#图
clb =fig.colorbar(acf1, ax=ax1)
clb.ax.set_title('          IP(ppm)',fontdict={'fontsize': 10})
ax1.set_ylabel("lineNumber", labelpad = -1.,size=12,)
ax1.set_xlabel("X(m)", labelpad = -1.,size=12,)
ax1.set_title(titles[idFig])
ax1.annotate(FigName[idFig], FigSubNameLoc, color='k',size=14,)
#===========================================
plt.savefig(saveFigFile, bbox_inches = 'tight')
plt.show()