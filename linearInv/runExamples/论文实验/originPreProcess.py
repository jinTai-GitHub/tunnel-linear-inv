import sys,os
cwdPath=os.getcwd()
print(cwdPath)
sys.path.append(cwdPath) 
import module.moduleTunnel.lineEMI as homoEMI
import time
import numpy as np

xSize = 31 #xSize 个单元
ySize = 30 #ySize 个单元
zSize = 30 #xSize 个单元
# 间隔 0.1m
xCoord = np.linspace(-4.5, 4.5, xSize) # 
yCoord = np.linspace(-5, 5, (ySize+1))
zCoord = np.linspace(-5.5, 5.5, (zSize+1))

#调节测线装置配置
channelSize = 4
configration = np.array([0, 1, 2, 3],dtype=np.uint64)# linNum*[0,1,0,1]
offsetX = np.array([5., 5.0, 6., 6.1],dtype=np.double)
offsetY = np.zeros(np.shape(offsetX))
offsetZ = np.zeros(np.shape(offsetX))

#装置的源位置，y,z
sLocx = np.zeros((channelSize, xSize), dtype=np.double)
for idC in range(channelSize):
    sLocx[idC,:] = xCoord.copy()
sLocy  = np.zeros(channelSize,dtype=np.double)
sLocz  = np.zeros(channelSize,dtype=np.double)

sysEMI = homoEMI.cyEMI(xCoord,yCoord,zCoord,
                    offsetX = offsetX,offsetY = offsetY,offsetZ=offsetZ,
                    configration =configration,
                    sourceI = 1.0,
                    sourceArea =1.0,
                    sourceFreq =1e5,
                    airSigma = 1e-8)
sLocz = np.zeros(channelSize,dtype=np.double)
sLocz=sLocz.flatten().astype(np.double)
sysEMI.setSourceLoc(sLocx,sLocy,sLocz)
chiHomoSpace =np.ones((zSize,ySize,xSize), dtype=np.complex128)
sysEMI.setChiTotal(chiHomoSpace)
dxdydz = (xCoord[1]-xCoord[0])*(yCoord[1]-yCoord[0])*(zCoord[1]-zCoord[0])

ptX=xSize
ptY=ySize
ptZ=zSize

# x 变化最快！
channel = [0,1,2,3]
sensFunc =np.zeros((ptZ,ptY,ptX))
idC =0
xLocMat = np.zeros((ptZ,ptY,ptX))
yLocMat = np.zeros((ptZ,ptY,ptX))
zLocMat = np.zeros((ptZ,ptY,ptX))
for idz in range(ptZ):
    zLoc =0.5*zCoord[idz]+0.5*zCoord[idz+1]
    # if (zLoc>-1 and zLoc <1.0):
    #     sensFunc[idz,:,:]=0.0
    #     continue
    for idy in range(ptY):
        yLoc = 0.5*yCoord[idy]+0.5*yCoord[idy+1]
        for idx in range(ptX):
            sensFunc[idz,idy,idx] = np.real(sysEMI.sensElemIP(xCoord[idx], yLoc, zLoc, -0.5*offsetX[idC], 0.0, 0.0,channel[idC])/dxdydz)
            xLocMat[idz,idy,idx]  = xCoord[idx]
            yLocMat[idz,idy,idx]  = yLoc
            zLocMat[idz,idy,idx]  = zLoc

print(np.max(sensFunc))
print(np.min(sensFunc))
maxInfluence = np.max(np.abs(sensFunc))
minInfluence = np.min(np.abs(sensFunc))
print(maxInfluence, minInfluence)
plotData =sensFunc.copy()
max1 = np.max(plotData)
min1 = np.min(plotData)
for idz in range(np.size(plotData,0)):
    for idy in range(np.size(plotData,1)):
        for idx in range(np.size(plotData,2)):
            if plotData[idz,idy,idx]>0:
                plotData[idz,idy,idx] /= max1
            else:
                plotData[idz,idy,idx] /= -1*min1
print(np.max(plotData))
print(np.min(plotData))

orginMat = np.zeros((ptZ*ptY*ptX, 4))
orginMat[:,0] = xLocMat.reshape(ptX*ptY*ptZ)
orginMat[:,1] = yLocMat.reshape(ptX*ptY*ptZ)
orginMat[:,2] = zLocMat.reshape(ptX*ptY*ptZ)
orginMat[:,3] = plotData.reshape(ptX*ptY*ptZ)
# np.savetxt('sensFuncPREPx21.csv', sensFunc.reshape((ptX*ptY*ptZ,-1)), delimiter = ',')
np.savetxt('originHCP10.csv', orginMat, delimiter = ',')