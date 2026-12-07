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

saveDataName ='outData/Fig67Data_lambdaYZ_0806.npz'
saveDataName = os.path.split(os.path.realpath(__file__))[0]+'/'+saveDataName
saveFigFile = 'outData/Fig67Data_lambdaYZ_0806.png'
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

plotY = lambdaXYZ
print(lambdaXYZ)
plotX = np.zeros(np.shape(plotY))
for idx in range(np.size(plotY)):
    chiInv = saveChiInvList[idx]
    normVec = (chiInv-saveChiTrue).flatten()
    plotX[idx] = np.linalg.norm(normVec)

from cProfile import label
import numpy as np
x = np.linspace(-10,10,101)
y = np.cos(0.2*x)

from tkinter import Scale
import matplotlib.cm as cm
import matplotlib.colors as mcolors
import matplotlib.pyplot as plt
plt.rc('font', family='Times New Roman')

fig = plt.figure(figsize=(4,3),dpi=600)
ax1 = fig.add_subplot(111)
ax1.loglog(plotY, plotX,'k-', label=None)
ax1.scatter(plotY, plotX, label=None,marker='o',s=15, c='none', edgecolors='k')
ax1.legend()
ax1.set_ylabel(r"$\parallel \Delta\chi^{inversion} - \Delta\chi^{synthesis} \parallel^2$")
ax1.set_xlabel(r"$\lambda_{yz}^2$")
ax1.grid()
ax1.legend(fontsize='small',
          markerscale =1, scatterpoints=1,
          loc="upper right",
          frameon=False)
plt.savefig(saveFigFile, bbox_inches = 'tight')
