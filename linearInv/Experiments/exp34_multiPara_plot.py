import sys,os
sys.path.append(".")
import time
import numpy as np
import myColor
from turtle import color
import module.moduleTunnel.lineEMI as homoEMI

saveDataName ='exp34Data/exp34Data.npz'
saveDataName = os.path.split(os.path.realpath(__file__))[0]+'/'+saveDataName

saveFigFile = 'exp34Data/exp34_RegulazationPara.png'
saveFigFile = os.path.split(os.path.realpath(__file__))[0]+'/'+saveFigFile

file = np.load(saveDataName, allow_pickle=True)
betaArr = file['betaArr']
axArr = file['axArr']
ayArr = file['ayArr']
azArr = file['azArr']
betaLogs = file['betaLogs']
axLog = file['axLog']
ayLog = file['ayLog']
azLog = file['azLog']
saveBgIP = file['saveBgIP']
saveIP = file['saveIP']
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
xSize = np.size(betaArr)
xCoord = np.linspace(0, xSize-1,  xSize)
xMax = 15
xMin = -15
dKx = 2*np.pi/(xMax-xMin)
KxCoord = np.linspace(0, xSize-1, xSize)-(xSize-1)//2
KxCoord = KxCoord*dKx
pltAx = np.roll(axArr, (xSize-1)//2)
pltAy = np.roll(ayArr, (xSize-1)//2)
pltAz = np.roll(azArr, (xSize-1)//2)
pltBx = np.roll(betaArr, (xSize-1)//2)

fig = plt.figure(figsize=(6,2.5),dpi=600)
ax1 = fig.add_subplot(111)

ax1.scatter(KxCoord, pltAx, marker='s', s=10,  edgecolors=mc.Mycolor(255, 195, 0).hex, c='none', label=r'$\alpha_{mx}$')
ax1.scatter(KxCoord, pltAy, marker='>', s=10,  edgecolors=mc.Mycolor(164, 5, 69).hex, c='none', label=r'$\alpha_{my}$')
ax1.scatter(KxCoord, pltAz,marker='<', s=10,   edgecolors=mc.Mycolor(75, 101, 175).hex, c='none', label=r'$\alpha_{mz}$')
# ax1.plot(xCoord, azArr,'b',marker='o', label=r'$\alpha_{mz}$')
# ax1.scatter(xCoord, yCoord, label='IP in tunnel', marker='o',s=15, c='none',edgecolors='k')
ax1.legend()
ax1.set_xlabel(r"$K_x$")
ax1.set_ylabel(r"Regularization parameter ($\alpha_{mx}, \alpha_{my}, \alpha_{mz}$)")
ax1.set_yscale('log')
ax1.set_ylim([1e-18, 1e1])
ax1.grid()
ax1.legend(fontsize='small',
          markerscale =1, scatterpoints=1,
          loc='center left',
          frameon=True)
ax2 = ax1.twinx()
ax2.scatter(KxCoord, pltBx, c='k',marker='o', s=18, edgecolors='none', label=r'$\beta$')
ax2.set_ylabel(r"Regularization parameter ($\beta$)")
ax2.legend(fontsize='small',
          markerscale =1, scatterpoints=1,
          loc='center right',
          frameon=True)
plt.savefig(saveFigFile, bbox_inches = 'tight')
