import sys
import os
print(os.getcwd())
import numpy as np
import evaluateIP
bgRhos = 100
bgMu = 1.01
freqList = [1000, 5000, 9000]
depth = np.array([-2, 0, 0.3, 0.3+0.5])
src = np.array([0, 0, -0.2, 0, 90])
rec = np.array([2, 0, -0.2, 0, 90])
chi_lim = [-4, np.log10(.3)]
sigma_lim = [-2, 2]
saveDataName ='exp31Data/data01_IPC.npz'
runFigFile = 'exp31_plotDataVer1_IPC.py'

################################################################
saveDataName = os.path.split(os.path.realpath(__file__))[0]+'/'+saveDataName
runFigFile = os.path.split(os.path.realpath(__file__))[0]+'/'+runFigFile
print("start calculation...")
################################################################
################################################################
################################################################
bg_elecRhos = np.array([bgRhos, 1e20, bgRhos, bgRhos, bgRhos])
bg_magMu = np.array([bgMu, 1.0, bgMu, bgMu, bgMu])
# ylim = [-4, np.log10(.3)]

varibleList1 = np.logspace(chi_lim[0], chi_lim[1], 41)
varibleList2 = np.logspace(sigma_lim[0], sigma_lim[1], 41)
dataSize1 = np.size(varibleList1)
dataSize2 = np.size(varibleList2)
IP_T = np.zeros((dataSize1,dataSize2))
IP_I = np.zeros((dataSize1,dataSize2))
IP_M = np.zeros((dataSize1,dataSize2))
IP_C = np.zeros((dataSize1,dataSize2))
B = np.zeros((dataSize1,dataSize2))

plotDataList =[]
IPT_list = []
IPI_list = []
IPM_list = []
IPC_list = []
for idF in range(np.size(freqList)):
    freq=freqList[idF]
    for idx in range(dataSize1):
        magMu = np.array([bgMu, 1.0, bgMu,bgMu+varibleList1[idx], bgMu])
        for idy in range(dataSize2):
            elecRhos = np.array([bgRhos, 1e20, bgRhos, bgRhos/varibleList2[idy], bgRhos])
            (IP_T[idx,idy],IP_I[idx,idy],IP_M[idx,idy],IP_C[idx,idy]) =evaluateIP.evaluateIP(depth,elecRhos,bg_elecRhos,magMu,bg_magMu,freq,src,rec)
    plotDataTemp = 100*(np.abs(IP_M-IP_T-1e-10*np.min(IP_T))/np.abs(IP_T-IP_C)).T
    IPT_list.append(IP_T)
    IPI_list.append(IP_I)
    IPM_list.append(IP_M)
    IPC_list.append(IP_C)
    if (freq==9000):
        plotDataFigC = plotDataTemp.copy()
    plotDataList.append(plotDataTemp)
np.savez(saveDataName, bgRhos=bgRhos, bgMu=bgMu, freqList=freqList, depth=depth, src=src, rec=src, chi_lim=chi_lim, sigma_lim=sigma_lim,plotDataFigC=plotDataFigC, plotDataList=plotDataList, IPT_list=IPT_list,IPI_list=IPI_list,IPM_list=IPM_list,IPC_list=IPC_list)

print(np.shape(IP_C))
print(np.shape(IPC_list))
print(np.shape(plotDataList))
print("Finished generate Data: ", saveDataName)
