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
xSize = 151
ySize = 60
zSize = 60
np.savetxt('outData/invMod_Fig7.csv', saveChiInvList[19].reshape((xSize*(ySize)*(zSize),-1)), delimiter = ',')
np.savetxt('outData/TrueMod_Fig7.csv', np.real(saveChiTrue).reshape((xSize*(ySize)*(zSize),-1)), delimiter = ',')