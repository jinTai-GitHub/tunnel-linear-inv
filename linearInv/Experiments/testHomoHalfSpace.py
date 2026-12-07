from distutils.command.config import config
import sys
# sys.path.append("../..") 
sys.path.append(".") 
import time 
import module.halfSpaceEMI.lineEMI as emi

import numpy as np
ySize = xSize = 401
zSize = 50
xCoord = np.linspace(-10, 10, xSize)
yCoord = xCoord.copy()
zCoord = np.linspace(0.0, 5, (zSize+1))
channelSize = 4
sHeight = np.array([-1.0, -1.0, -1.0, -1.0])
offsetX = np.array([1.0, 1.1, 2.0, 2.1])
configration = np.array([0, 1, 0, 1],dtype=np.uint64)

offsetY = np.zeros(np.shape(offsetX))
sysN1 = emi.cyEMI(xCoord,yCoord,zCoord,sHeight,
                    offsetX = offsetX,
                    offsetY = offsetY,
                    configration =configration,
                    sourceI = 1.0,
                    sourceArea =1.0,
                    sourceFreq =1e4,
                    airSigma = 1e-8)
# assign Chi
chiTrue =np.zeros((zSize,ySize,xSize), dtype=np.complex128)
chiTrue[10:, :, :]=0.05
# depth = (np.array([2, 5, 8, 11, 14]))
# depth = np.array([3, 6, 9, 12, 15])
# for idx in range(5):
#     chiTrue[depth[idx]:depth[idx]+10, 150:150+100, 115+idx*40: 115+idx*40+10] =0.005
sysN1.setChiTotal(chiTrue)
sysN1.setSigmaTotal(chiTrue*200)
t1 = time.time()
sysN1.genSenstiveMatrixIP()
sysN1.forwardIP()
preData = sysN1.getPreDataIP()
t2=time.time()
print('正演耗时: %.4f s' % ((t2-t1)))
import pymodule.plotobsData as plotObsData
print("offset:",offsetX)
print("height:", sHeight)
print("configration:", configration)
print(np.shape(preData))
print(np.real(preData[2, 201, 201])*1e6)
# plotObsData.plotObsData(xCoord,yCoord,1e6*preData, figSize=(12.5,8),filename='figureExample6.png', saveFlag=True)