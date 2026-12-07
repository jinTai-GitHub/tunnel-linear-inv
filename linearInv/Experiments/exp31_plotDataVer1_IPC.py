import numpy as np
import os, sys
loadDataFile = 'exp31Data/data01_IPC.npz'
saveFigFile = 'exp31Data/data01_FigIPC.png'

loadDataFile = os.path.split(os.path.realpath(__file__))[0]+'/'+loadDataFile
saveFigFile = os.path.split(os.path.realpath(__file__))[0]+'/'+saveFigFile
#################################################
file = np.load(loadDataFile, allow_pickle=True)
bgRhos=file['bgRhos']
bgMu=file['bgMu']
freqList=file['freqList']
depth=file['depth']
src=file['src']
rec=file['rec']
chi_lim=file['chi_lim']
sigma_lim=file['sigma_lim']
plotDataFigC = file['plotDataFigC']
plotDataList=file['plotDataList']
IPT_list=file['IPT_list']
IPI_list=file['IPI_list']
IPM_list=file['IPM_list']
IPC_list=file['IPC_list']

idF = 0
IP_M = IPM_list[2].T#要翻转才是画的结果
IP_T = IPT_list[2].T
IP_I = IPI_list[2].T
IP_C = IPC_list[2].T

print(np.shape(IP_T))

plotDataFigC = 100*(np.abs(IP_M-IP_T-1e-10*np.min(IP_T))/np.abs(IP_T))

varibleList1 = np.logspace(chi_lim[0], chi_lim[1], 41)
varibleList2 = np.logspace(sigma_lim[0], sigma_lim[1], 41)
#################################################
from tkinter import Scale
import matplotlib.cm as cm
import matplotlib.colors as mcolors
import matplotlib.pyplot as plt
plt.rc('font', family='Times New Roman')
import myColor
def plotCircle(x0,y0,a,b):
    s = np.linspace(0,np.pi*2,51)
    y = y0+b*np.sin(s)
    x = x0+a*np.cos(s)
    return x,y
#################################################
fig = plt.figure(figsize=(10,9),dpi=600)
FigureShape = (3,14)
#=====================================
#infomation
#=====================================
ax1 = plt.subplot2grid(shape=FigureShape,
                        loc=(2,0), 
                        rowspan=1, 
                        colspan=1, )
ax1.plot([0,0],[0,0])
ax1.set_xlim([0,2])
ax1.set_ylim([0,2])
ax1.annotate(rf'$\sigma_0$ = {1/bgRhos:{6}.{4}} S/m', (0,2), color='k',size=12,)
ax1.annotate(rf'$\chi_0$ = {bgMu-1.0:{6}.{4}} [SI]', (0,1.8), color='k',size=12,)
ax1.annotate(rf'd4 = {depth[-1]-depth[-2] :{6}.{4}} m', (0, 1.6), color='k',size=12,)
ax1.annotate(rf'$f$ = {freqList[-1] :{6}} Hz', (0, 1.4), color='k',size=12,)
axisThis = plt.gca()
axisThis.spines['left'].set_visible(False)
axisThis.spines['right'].set_visible(False)
axisThis.spines['top'].set_visible(False)
axisThis.spines['bottom'].set_visible(False)
ax1.set_xticks([])#移除刻度线(数值)
ax1.set_yticks([])#移除刻度线(数值)
ax1.tick_params(bottom=False,top=False,left=True,right=False)#移除刻度线(小尖尖)
#=====================================
#Figure a model 背景
#=====================================
ax1 = plt.subplot2grid(shape=FigureShape,
                        loc=(0,0), 
                        rowspan=1, 
                        colspan=2, )
xRange = [0, 3]
yRange = [-3.5 , 2.2]

xTopBot = np.linspace(xRange[0], xRange[1], 15)
yTop = np.random.random(np.size(xTopBot))*0.2+yRange[1]-0.2
yTop[0]=yTop[-1]= yRange[1]
yBot = np.random.random(np.size(xTopBot))*0.2+yRange[0]
yBot[0]=yBot[-1]= yRange[0]

tx,ty = plotCircle(0.5,-0.3, 0.3, 0.1)
rx,ry = plotCircle(2.5,-0.3, 0.3, 0.1)
ax1.plot(tx,ty,'k-',)
ax1.plot(rx,ry,'k-',)

ax1.plot(xTopBot, xTopBot*0-2,'k-',)
ax1.plot(xTopBot, xTopBot*0+0.,'k-',)
ax1.plot(xTopBot, yTop,'k-',)
ax1.plot(xTopBot, yBot,'k-',)

ax1.set_xlim(xRange)
ax1.set_ylim(yRange) 

ax1.fill_between(xTopBot, y1=yBot, y2=-2, color=myColor.colorGroup1[0].hex)
ax1.fill_between(xTopBot, y1=0, y2=0.3, color=myColor.colorGroup1[0].hex)
ax1.fill_between(xTopBot, y1=0.3, y2=0.8, color=myColor.colorGroup1[-2].hex)
ax1.fill_between(xTopBot, y1=0.8, y2=yTop, color=myColor.colorGroup1[0].hex)

ax1.annotate('', xy=(0.4, -0.3), xytext=(2.6, -0.3), arrowprops=dict(arrowstyle="<->", color=myColor.colorGroup1[1].hex))#文本起始位置
ax1.text(1.1, -0.35,'2.0 m', fontdict={'size':10,'color':'k'}) #文本起始位置
ax1.annotate('Tx', (0.3, -0.5))
ax1.annotate('Rx', (2.3, -0.5))
ax1.annotate('(a)', (0.1, -3.), color='w',size=14,)
ax1.annotate(r'$\sigma_0$', (1, 0.65), color='w',size=12,)
ax1.annotate(r'$\chi_a$', (2,0.65), color='w',size=12,)
ax1.annotate(r'$\sigma_0$', (1.5,-2.2), color='w',size=12,)
ax1.annotate(r'$\sigma_0$', (1.5, 1.5), color='w',size=12,)
ax1.set_ylabel('Depth(m)')
ax1.invert_yaxis()
axisThis = plt.gca()
axisThis.spines['left'].set_visible(False)
axisThis.spines['right'].set_visible(False)
axisThis.spines['top'].set_visible(False)
axisThis.spines['bottom'].set_visible(False)
ax1.set_xticks([])#移除刻度线(数值)
ax1.set_yticks([])#移除刻度线(数值)
ax1.tick_params(bottom=False,top=False,left=False,right=False)#移除刻度线(小尖尖)

#=====================================
#Figure b model abnomal
#=====================================
ax1 = plt.subplot2grid(shape=FigureShape,
                        loc=(1,0), 
                        rowspan=1, 
                        colspan=2, )
xRange = [0, 3]
yRange = [-3.5 , 2.2]

tx,ty = plotCircle(0.5,-0.3, 0.3, 0.1)
rx,ry = plotCircle(2.5,-0.3, 0.3, 0.1)
ax1.plot(tx,ty,'k-',)
ax1.plot(rx,ry,'k-',)

ax1.plot(xTopBot, xTopBot*0-2,'k-',)
ax1.plot(xTopBot, xTopBot*0+0.,'k-',)
ax1.plot(xTopBot, xTopBot*0+0.3,'k-',)
ax1.plot(xTopBot, xTopBot*0+0.8,'k-',)
ax1.plot(xTopBot, yTop,'k-',)
ax1.plot(xTopBot, yBot,'k-',)

ax1.set_xlim(xRange)
ax1.set_ylim(yRange) 


ax1.fill_between(xTopBot, y1=yBot, y2=-2, color=myColor.colorGroup1[0].hex)
ax1.fill_between(xTopBot, y1=0, y2=0.3, color=myColor.colorGroup1[0].hex)
ax1.fill_between(xTopBot, y1=0.3, y2=0.8, color=myColor.colorGroup1[-3].hex)
ax1.fill_between(xTopBot, y1=0.8, y2=yTop, color=myColor.colorGroup1[0].hex)

ax1.annotate('', xy=(0.4, -0.3), xytext=(2.6, -0.3), arrowprops=dict(arrowstyle="<->", color=myColor.colorGroup1[1].hex))#文本起始位置
ax1.text(1.1, -0.35,'2.0 m', fontdict={'size':10,'color':'k'}) #文本起始位置
ax1.annotate('Tx', (0.3, -0.5))
ax1.annotate('Rx', (2.3, -0.5))
ax1.annotate('(b)', (0.1, -3.), color='w',size=14,)
ax1.annotate(r'$\sigma_a$', (1, 0.65), color='w',size=12,)
ax1.annotate(r'$\chi_a$', (2,0.65), color='w',size=12,)
ax1.annotate(r'$\sigma_0$', (1.5,-2.2), color='w',size=12,)
ax1.annotate(r'$\sigma_0$', (1.5, 1.5), color='w',size=12,)
axisThis = plt.gca()
axisThis.spines['right'].set_visible(True)
axisThis.spines['top'].set_visible(False)
axisThis.spines['bottom'].set_visible(False)
ax1.invert_yaxis()
ax1.set_ylabel('Depth(m)')
ax1.set_xticks([])#移除刻度线(数值)
# ax1.set_yticks([])#移除刻度线(数值)
# ax1.yaxis.tick_right()
ax1.tick_params(bottom=False,top=False,left=True,right=False)#移除刻度线(小尖尖)
#=====================================
#Figure c IPT
#=====================================
ax1 = plt.subplot2grid(shape=FigureShape,
                        loc=(0,3), 
                        rowspan=1, 
                        colspan=5, )
levelsN=100
xGrid,yGrid = np.meshgrid(varibleList1,varibleList2)
cmap = cm.get_cmap('RdBu_r',levelsN)
newCmap = cmap(np.linspace(0,1,256))#色标分片
cmap = mcolors.ListedColormap(newCmap[50:200])#截取(去掉太红太蓝的)

acf1 = ax1.contourf(yGrid, xGrid, IP_T, levels=levelsN, cmap=cmap)#图
ax1.annotate(r'(c) IP$_T$', (1.5e-2, 1.45e-1), color='k',size=14,)
clb=fig.colorbar(acf1, ax=ax1)
clb.ax.set_title(r'IP$_T$(ppm)',fontdict={'fontsize': 10})
ax1.set_ylabel(r"$\chi_a$ (SI)", labelpad = -1.)
ax1.set_xlabel(r"$\sigma_a / \sigma_0 $", labelpad = -1.)
ax1.set_xscale('log'), ax1.set_yscale('log'), ax1.grid()

#=====================================
#Figure d IPC
#=====================================
ax1 = plt.subplot2grid(shape=FigureShape,
                        loc=(1,3), 
                        rowspan=1, 
                        colspan=5, )
levelsN=100
xGrid,yGrid = np.meshgrid(varibleList1,varibleList2)
cmap = cm.get_cmap('RdBu_r',levelsN)
newCmap = cmap(np.linspace(0,1,256))#色标分片
cmap = mcolors.ListedColormap(newCmap[50:200])#截取(去掉太红太蓝的)

acf1 = ax1.contourf(yGrid, xGrid, IP_C, levels=levelsN, cmap=cmap)#图
ax1.annotate(r'(d) IP$_C$', (1.5e-2, 1.45e-1), color='w',size=14,)
clb=fig.colorbar(acf1, ax=ax1)
clb.ax.set_title(r'IP$_C$(ppm)',fontdict={'fontsize': 10})
ax1.set_ylabel(r"$\chi_a$ (SI)", labelpad = -1.)
ax1.set_xlabel(r"$\sigma_a / \sigma_0 $", labelpad = -1.)
ax1.set_xscale('log'), ax1.set_yscale('log'), ax1.grid()
#=====================================
#Figure e IPM
#=====================================
ax1 = plt.subplot2grid(shape=FigureShape,
                        loc=(0,9), 
                        rowspan=1, 
                        colspan=5, )
levelsN=100
xGrid,yGrid = np.meshgrid(varibleList1,varibleList2)
cmap = cm.get_cmap('RdBu_r',levelsN)
newCmap = cmap(np.linspace(0,1,256))#色标分片
cmap = mcolors.ListedColormap(newCmap[50:200])#截取(去掉太红太蓝的)

acf1 = ax1.contourf(yGrid, xGrid, IP_M, levels=levelsN, cmap=cmap)#图
ax1.annotate(r'(e) IP$_M$', (1.5e-2, 1.45e-1), color='k',size=14,)
clb=fig.colorbar(acf1, ax=ax1)
clb.ax.set_title(r'IP$_M$(ppm)',fontdict={'fontsize': 10})
ax1.set_ylabel(r"$\chi_a$ (SI)", labelpad = -1.)
ax1.set_xlabel(r"$\sigma_a / \sigma_0 $", labelpad = -1.)
ax1.set_xscale('log'), ax1.set_yscale('log'), ax1.grid()
#=====================================
#Figure f IPI
#=====================================
ax1 = plt.subplot2grid(shape=FigureShape,
                        loc=(1,9), 
                        rowspan=1, 
                        colspan=5, )
levelsN=100
xGrid,yGrid = np.meshgrid(varibleList1,varibleList2)
cmap = cm.get_cmap('RdBu_r',levelsN)
newCmap = cmap(np.linspace(0,1,256))#色标分片
cmap = mcolors.ListedColormap(newCmap[50:200])#截取(去掉太红太蓝的)

acf1 = ax1.contourf(yGrid, xGrid, IP_I, levels=levelsN, cmap=cmap)#图
ax1.annotate(r'(f) IP$_I$', (1.5e-2, 1.45e-1), color='w',size=14,)
clb=fig.colorbar(acf1, ax=ax1)
clb.ax.set_title(r'IP$_I$(ppm)',fontdict={'fontsize': 10})
ax1.set_ylabel(r"$\chi_a$ (SI)", labelpad = -1.)
ax1.set_xlabel(r"$\sigma_a / \sigma_0 $", labelpad = -1.)
ax1.set_xscale('log'), ax1.set_yscale('log'), ax1.grid()

#=====================================
#Figure g RD
#=====================================
ax1 = plt.subplot2grid(shape=FigureShape,
                        loc=(2,3), 
                        rowspan=1, 
                        colspan=5, )
levelsN=100
xGrid,yGrid = np.meshgrid(varibleList1,varibleList2)
cmap = cm.get_cmap('RdBu_r',levelsN)
newCmap = cmap(np.linspace(0,1,256))#色标分片
cmap = mcolors.ListedColormap(newCmap[50:200])#截取(去掉太红太蓝的)


cc1 = ax1.contour(yGrid, xGrid, plotDataFigC, linewidths = 1.,colors='k', linestyles='-',levels=[5],extend='both')#线,画出values = 0和5的那一条等值线
# ax1.clabel(cc1, fontsize=12)#画上等值线值
acf1 = ax1.contourf(yGrid, xGrid, plotDataFigC, levels=levelsN, cmap=cmap)#图
def invLgX(x):
    return 1.0/x
ax1.text(x=5e-2,y=1e-2,s=r'Relative Difference <5%',
         fontdict=dict(fontsize=12, color='k',family='Times New Roman',),#字体属性字典
         #添加文字背景色
         bbox={'facecolor': '#74C476', #填充色
              'edgecolor':'r',#外框色
               'alpha': 0.5, #框透明度
               'pad': 2,#本文与框周围距离 
              }
)
ax1.text(x=2.4e0,y=1.1e-4,s=r'Relative Difference >5%',rotation=55,
         fontdict=dict(fontsize=12, color='k',family='Times New Roman',),#字体属性字典
         #添加文字背景色
         bbox={'facecolor': '#74C476', #填充色
              'edgecolor':'r',#外框色
               'alpha': 0.5, #框透明度
               'pad': 2,#本文与框周围距离 
              }
)
ax1.annotate('(g) ', (1.5e-2, 1.45e-1), color='w',size=14,)
fig.colorbar(acf1, ax=ax1, label= r'Relative Difference (%)')
ax1.set_ylabel(r"$\chi_a$ (SI)", labelpad = -1.)
ax1.set_xlabel(r"$\sigma_a / \sigma_0 $", labelpad = -1.)
ax1.set_xscale('log')
ax1.set_yscale('log')
# ax1.set_title(r"relative Error")
ax1.grid()

#=====================================
#Figure h
#=====================================
ax1 = plt.subplot2grid(shape=FigureShape, 
                       loc=(2,9), 
                        rowspan=1, 
                        colspan=5, )
levelsN=100
xGrid,yGrid = np.meshgrid(varibleList1,varibleList2)
cmap = cm.get_cmap('RdBu_r',levelsN)
newCmap = cmap(np.linspace(0,1,256))#色标分片
cmap = mcolors.ListedColormap(newCmap[50:200])#截取(去掉太红太蓝的)

cc1 = ax1.contour(yGrid, xGrid, plotDataList[0], linewidths = 1., linestyles='-',levels=[5],extend='both')#线
cc1 = ax1.contour(yGrid, xGrid, plotDataList[1], linewidths = 1., linestyles='-',levels=[5],extend='both')#线
cc1 = ax1.contour(yGrid, xGrid, plotDataList[2], linewidths = 1., linestyles='-',levels=[5],extend='both')#线

ax1.text(x=5e-2,y=1e-2,s=r'Relative Difference <5%',
         fontdict=dict(fontsize=12, color='k',family='Times New Roman',),#字体属性字典
         #添加文字背景色
         bbox={'facecolor': '#74C476', #填充色
              'edgecolor':'r',#外框色
               'alpha': 0.5, #框透明度
               'pad': 2,#本文与框周围距离 
              }
)
ax1.annotate('(h)', (1.5e-2, 1.45e-1), color='k',size=14,)
# acf1 = ax1.contourf(yGrid, xGrid, plotDataList[2], levels=levelsN, cmap=cmap)#图
ax1.set_ylabel(r"$\chi_a$ (SI)", labelpad = -1.)
ax1.set_xlabel(r"$\sigma_a / \sigma_0 $", labelpad = -1.)
ax1.set_xscale('log')
ax1.set_yscale('log')
ax1.grid()

plt.savefig(saveFigFile, bbox_inches = 'tight')