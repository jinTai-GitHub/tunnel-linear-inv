import sys,os
sys.path.append(".")
import time
import numpy as np
import myColor
from turtle import color
import module.moduleTunnel.lineEMI as homoEMI

saveDataName ='exp34Data/exp34Data.npz'
saveDataName = os.path.split(os.path.realpath(__file__))[0]+'/'+saveDataName

saveFigFile = 'exp34Data/exp34_Forward.png'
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
predIP = file['predIP']
saveChiTrue = file['saveChiTrue']
invMod = file['invMod']
#####################################################
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import matplotlib.colors as mcolors
plt.rc('font', family='Times New Roman')
from cProfile import label
import myColor as mc
import numpy as np
#####################################################
# Fig6 正演结果
xSize = 101 #xSize 个单元
ySize = 40 #ySize 个单元
zSize = 40 #xSize 个单元
# 间隔 0.1m
xCoord = np.linspace(-15, 15, xSize) # 
lineNum = 32
sideLNum =int(lineNum/4)
forData = saveIP-saveBgIP
predData = predIP
reData = forData.copy()
plotDataList=[]
#trueData
for idx in range(4):
    tempData = forData[idx::4,:]*1e6
    # print(np.shape(tempData))
    addData = np.zeros(np.shape(tempData))
    addData[0:sideLNum,:]=np.real(tempData[0:sideLNum,:])
    addData[sideLNum:sideLNum*2,:]=np.real(tempData[sideLNum*3:sideLNum*4,:])
    addData[sideLNum*2:sideLNum*3,:]= np.real(tempData[sideLNum*2:sideLNum:-1,:])
    addData[sideLNum*3:sideLNum*4,:]= np.real(tempData[sideLNum*3:sideLNum*2:-1,:])
    plotDataList.append(addData.T)
#predData
for idx in range(4):
    tempData = predData[idx::4,:]*1e6
    # print(np.shape(tempData))
    addData = np.zeros(np.shape(tempData))
    addData[0:sideLNum,:]=np.real(tempData[0:sideLNum,:])
    addData[sideLNum:sideLNum*2,:]=np.real(tempData[sideLNum*3:sideLNum*4,:])
    addData[sideLNum*2:sideLNum*3,:]= np.real(tempData[sideLNum*2:sideLNum:-1,:])
    addData[sideLNum*3:sideLNum*4,:]= np.real(tempData[sideLNum*3:sideLNum*2:-1,:])
    plotDataList.append(addData.T)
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
FigName = ['(a)','(b)','(c)','(d)','(e)','(f)','(g)', '(h)']
FigSubNameLoc = (-12, 27)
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
clb.ax.set_title('IP(ppm)',fontdict={'fontsize': 10})
ax1.annotate(FigName[idFig], FigSubNameLoc, color='k',size=14,)
ax1.set_ylabel("lineNumber", labelpad = -1.)
ax1.set_xlabel("X(m)", labelpad = -1.)
ax1.set_title("HCP1.0")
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
clb.ax.set_title('IP(ppm)',fontdict={'fontsize': 10})
ax1.set_ylabel("lineNumber", labelpad = -1.)
ax1.set_xlabel("X(m)", labelpad = -1.)
ax1.set_title("HCP2.0")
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
clb.ax.set_title('IP(ppm)',fontdict={'fontsize': 10})
ax1.set_ylabel("lineNumber", labelpad = -1.)
ax1.set_xlabel("X(m)", labelpad = -1.)
ax1.set_title("PREPx1.1")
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
clb.ax.set_title('IP(ppm)',fontdict={'fontsize': 10})
ax1.set_ylabel("lineNumber", labelpad = -1.)
ax1.set_xlabel("X(m)", labelpad = -1.)
ax1.set_title("PREPx2.1")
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
clb.ax.set_title('IP(ppm)',fontdict={'fontsize': 10})
ax1.set_ylabel("lineNumber", labelpad = -1.)
ax1.set_xlabel("X(m)", labelpad = -1.)
ax1.set_title("HCP1.0")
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
clb.ax.set_title('IP(ppm)',fontdict={'fontsize': 10})
ax1.set_ylabel("lineNumber", labelpad = -1.)
ax1.set_xlabel("X(m)", labelpad = -1.)
ax1.set_title("HCP2.0")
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
clb.ax.set_title('IP(ppm)',fontdict={'fontsize': 10})
ax1.set_ylabel("lineNumber", labelpad = -1.)
ax1.set_xlabel("X(m)", labelpad = -1.)
ax1.set_title("PREPx1.1")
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
clb.ax.set_title('IP(ppm)',fontdict={'fontsize': 10})
ax1.set_ylabel("lineNumber", labelpad = -1.)
ax1.set_xlabel("X(m)", labelpad = -1.)
ax1.set_title("PREPx2.1")
ax1.annotate(FigName[idFig], FigSubNameLoc, color='k',size=14,)
#===========================================

plt.savefig(saveFigFile, bbox_inches = 'tight')
plt.show()