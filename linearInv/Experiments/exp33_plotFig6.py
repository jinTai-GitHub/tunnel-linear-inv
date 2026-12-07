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

saveDataName ='exp33Data/Fig67Data.npz'
saveDataName = os.path.split(os.path.realpath(__file__))[0]+'/'+saveDataName
saveFigFile = 'exp33Data/Fig6Fig.png'
saveFigFile = os.path.split(os.path.realpath(__file__))[0]+'/'+saveFigFile



file = np.load(saveDataName, allow_pickle=True)
lambdaXYZ = file['lambdaXYZ']
saveBgIP = file['saveBgIP']
saveIP = file['saveIP']
saveChiTrue = file['saveChiTrue']
saveChiInvList = file['saveChiInvList']
print(np.shape(lambdaXYZ))
print(np.shape(saveBgIP))
print(np.shape(saveIP))
print(np.shape(saveChiTrue))
print(np.shape(saveChiInvList))

##############################################################
#初始化
xSize = 151 #xSize 个单元
ySize = 60 #ySize 个单元
zSize = 60 #xSize 个单元
# 间隔 0.1m
xCoord = np.linspace(-15, 15, xSize) # 
lineNum = 40
forData = np.real(saveIP-saveBgIP)
reData = forData.copy()
plotDataList=[]
for idx in range(4):
    tempData = forData[idx::4,:]*1e6
    print(np.shape(tempData))
    addData = np.zeros(np.shape(tempData))
    addData[0:10,:]=tempData[0:10,:]
    addData[10:20,:]=tempData[30:40,:]
    addData[20:30,:]= tempData[20:10:-1,:]
    addData[30:40,:]= tempData[30:20:-1,:]
    plotDataList.append(np.real(addData.T))

fig = plt.figure(figsize=(6.5,6),dpi=600)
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
gridShape = (9,11)
gridX1 = 6
gridY1 = 5
#===========================================
#figure 1
#===========================================
ax1 = plt.subplot2grid(shape=gridShape, loc=(0,0), 
                        rowspan=4, 
                        colspan=5, )
vals = plotDataList[0]
cmap = cm.get_cmap('RdBu_r',levelsN)
newCmap = cmap(np.linspace(0,1,256))#色标分片
cmap = mcolors.ListedColormap(newCmap[10:240])#截取(去掉太红太蓝的)
acf1 = ax1.contourf(xPlotGrid,lPlotGrid, vals, levels=levelsN,cmap=cmap,)#图
clb =fig.colorbar(acf1, ax=ax1)
clb.ax.set_title('IP(ppm)',fontdict={'fontsize': 10})
ax1.set_ylabel("lineNumber", labelpad = -1.)
ax1.set_xlabel("X(m)", labelpad = -1.)
ax1.set_title("HCP1.0")
ax1.annotate('(a)', (-14, 34), color='k',size=14,)
#===========================================
#figure 2
#===========================================
ax1 = plt.subplot2grid(shape=gridShape, loc=(0,gridX1), 
                        rowspan=4, 
                        colspan=5, )
vals = plotDataList[2]
acf1 = ax1.contourf(xPlotGrid,lPlotGrid, vals, levels=levelsN,cmap=cmap,)#图
clb =fig.colorbar(acf1, ax=ax1)
clb.ax.set_title('IP(ppm)',fontdict={'fontsize': 10})
ax1.set_ylabel("lineNumber", labelpad = -1.)
ax1.set_xlabel("X(m)", labelpad = -1.)
ax1.set_title("HCP2.0")
ax1.annotate('(b)', (-14, 34), color='k',size=14,)
#===========================================
#figure 3
#===========================================
ax1 = plt.subplot2grid(shape=gridShape, loc=(gridY1,0), 
                        rowspan=4, 
                        colspan=5, )
vals = plotDataList[1]
acf1 = ax1.contourf(xPlotGrid,lPlotGrid, vals, levels=levelsN, cmap=cmap,)#图
clb =fig.colorbar(acf1, ax=ax1)
clb.ax.set_title('IP(ppm)',fontdict={'fontsize': 10})
ax1.set_ylabel("lineNumber", labelpad = -1.)
ax1.set_xlabel("X(m)", labelpad = -1.)
ax1.set_title("PREPx1.1")
ax1.annotate('(c)', (-14, 34), color='k',size=14,)
#===========================================
#figure 4
#===========================================
ax1 = plt.subplot2grid(shape=gridShape, loc=(gridY1,gridX1), 
                        rowspan=4, 
                        colspan=5, )
vals = plotDataList[3]
acf1 = ax1.contourf(xPlotGrid,lPlotGrid, vals, levels=levelsN,cmap=cmap,)#图
clb =fig.colorbar(acf1, ax=ax1)
clb.ax.set_title('IP(ppm)',fontdict={'fontsize': 10})
ax1.set_ylabel("lineNumber", labelpad = -1.)
ax1.set_xlabel("X(m)", labelpad = -1.)
ax1.set_title("PREPx2.1")
ax1.annotate('(d)', (-14, 34), color='k',size=14,)
plt.savefig(saveFigFile, bbox_inches = 'tight')
plt.show()

