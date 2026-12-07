from re import T
import sys
sys.path.append(".") 
import time 
import  module.halfSpaceEMI.lineEMI  as emi
import numpy as np
import pymodule.plotVoxelModel as plotVoxelModel
import pymodule.plotobsData as plotobsData # 观测数据
ySize = xSize = 100
zSize = 100
xCoord = np.linspace(-5, 5, xSize)
yCoord = xCoord.copy()
zCoord = np.linspace(0.0, 1, (zSize+1))
sHeight = np.linspace(-0.5, -2.0, 5)
sysN1 = emi.cyEMI(xCoord,yCoord,zCoord,sHeight,
                    offsetX = 1.0,
                    offsetY = 0.0,
                    sourceI = 1.0,
                    sourceArea =1.0,
                    sourceFreq =10000,
                    airSigma = 1e-8)
# assign Chi
chiTrue =np.zeros((zSize,ySize,xSize), dtype=np.complex128)
depth = [3, 6, 9, 12, 15]
for idx in range(5):
    chiTrue[depth[idx]:depth[idx]+10, 25:25+50, 5+idx*20: 5+idx*20+10] =0.005
sysN1.setChiTotal(chiTrue)

t1 = time.time()
sysN1.genSenstiveMatrix()
sysN1.runFFTforward()
preData = sysN1.getPreviousData()
t2=time.time()
print('正演耗时: %.4f s' % ((t2-t1)))
plotobsData.plotObsData(xCoord,yCoord,preData,'pyFigures/dataObs.png')

t1 = time.time()
obsData = preData.copy()
sysN1.setObserveData(obsData)
sysN1.setLambda(0.1, 0.1, 15)
sysN1.ordinaryInv()
invModel = sysN1.getInverseModel()
t2=time.time()
print('反演耗时: %.4f s' % ((t2-t1)))

# model = sysN1.getInverseModel()
# modelPlot = model[::20,:,:]
# plotobsData.plotObsData(xCoord,yCoord,modelPlot, filename='pyFigures/modPreScile.png', saveFlag=True)
# plotobsData.plotObsData(xCoord,yCoord,chiTrue[::20,:,:], filename='pyFigures/modTrueScile.png', saveFlag=True)