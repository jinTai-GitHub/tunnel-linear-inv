import sys,os
sys.path.append(".")
import time
import numpy as np
import myColor
from turtle import color
import module.moduleTunnel.lineEMI as homoEMI

saveDataName ='exp33Data/Fig67Data_lambdaYZ_0806.npz'
saveDataName = os.path.split(os.path.realpath(__file__))[0]+'/'+saveDataName

runFig6File = 'exp33_plotFig7_Lcurve.py'
runFig6File = os.path.split(os.path.realpath(__file__))[0]+'/'+runFig6File

# runFigFile = 'exp31_plotDataVer1_IPC.py'
# runFigFile = os.path.split(os.path.realpath(__file__))[0]+'/'+runFigFile
print("start calculation...")

#网格参数
xSize = 151 #xSize 个单元
ySize = 60 #ySize 个单元
zSize = 60 #xSize 个单元
# 间隔 0.1m
xCoord = np.linspace(-15, 15, xSize) # 
yCoord = np.linspace(-15, 15, (ySize+1))
zCoord = np.linspace(-10, 20, (zSize+1))

zCoord2 = np.logspace(np.log10(10),np.log10(15),11)
zCoord1 = np.linspace(0, 10, 41)
zCoord = np.concatenate((-1*zCoord2[1:][::-1]+10, zCoord1, zCoord2[1:]))

yCoord1 = np.linspace(-5, 5, 41)
yCoord2 = np.logspace(np.log10(5),np.log10(10),11)
yCoord = np.concatenate((-1*yCoord2[1:][::-1], yCoord1, yCoord2[1:]))
print(np.size(yCoord))
print(np.size(zCoord))


#调节测线装置配置
#装置参数
lineNum = 40# 20 上下, 20左右
lineGroupNum= 4
channelSize = 4
configration = np.zeros((lineNum, channelSize), dtype= np.uint64)
configration[0:int(lineNum/2), [1,3]]=1 # 前半为水平 13 PREPx
configration[int(lineNum/2):lineNum, [0,2]]=2 #后半为垂直 02 HCP
configration[int(lineNum/2):lineNum, [1,3]]=3 #后半为垂直 13 PREPx
configration = configration.flatten()

offsetX =np.zeros((lineNum, channelSize), dtype= np.double)
for idx in range(lineNum):
    offsetX[idx,:] = np.array([1., 1.1, 2., 2.1],dtype=np.double)
offsetX=offsetX.flatten()
offsetY = np.zeros(np.shape(offsetX))
offsetZ = np.zeros(np.shape(offsetX))


#装置的源位置，y,z
#测线参数
sLocx = np.zeros((lineNum*channelSize, xSize), dtype=np.double)
for idC in range(lineNum*channelSize):
    sLocx[idC,:] = xCoord.copy()
tunnelSizeY = 4
tunnelSizeZ = 4
sourceHeight = 0.2
ptYRange = 0.5*tunnelSizeY-sourceHeight
ptZRange = 0.5*tunnelSizeZ-sourceHeight
#为每条测线channelSize个通道设置y位置
sLocy  = np.zeros((lineNum, channelSize),dtype=np.double)
for idL in range(int(lineNum/lineGroupNum)):
    for idhL in range(int(lineGroupNum/2)):
        sLocy[idL+idhL*int(lineNum/lineGroupNum),:] = np.linspace(-ptYRange, ptYRange,int(lineNum/lineGroupNum))[idL]
        sLocy[idL+(int(lineGroupNum/2)+idhL)*int(lineNum/lineGroupNum),:] = np.linspace(-ptYRange, ptYRange,int(lineGroupNum/2))[idhL]
sLocy = sLocy.flatten()
# print(sLocy)
#为每条测线channelSize个通道设置z位置
sLocz  = np.zeros((lineNum, channelSize),dtype=np.double)
for idL in range(int(lineNum/lineGroupNum)):
    for idhL in range(int(lineGroupNum/2)):
        sLocz[idL+idhL*int(lineNum/lineGroupNum),:] = np.linspace(5-ptZRange, 5+ptZRange,int(lineGroupNum/2))[idhL]
        sLocz[idL+(int(lineGroupNum/2)+idhL)*int(lineNum/lineGroupNum),:] = np.linspace(5-ptZRange, 5+ptZRange,int(lineNum/lineGroupNum))[idL]
sLocz = sLocz.flatten()
# print(sLocz)

##############################################################
#异常体位置
chiTrue = np.zeros((zSize,ySize,xSize),dtype= np.complex128)+0.1
cuList=[]
# 右边的
cube1 = [27, 33, 42, 48, 60, 70]
cuList.append(cube1)
cube2 = [27, 33, 42, 48, 80, 90]
cuList.append(cube2)
# 上边的
cube3 = [12, 18, 27, 33, 60, 70]
cuList.append(cube3)
cube4 = [12, 18, 27, 33, 80, 90]
cuList.append(cube4)
#角落的
cube5 = [12, 18, 42, 48, 60, 70]
cuList.append(cube5)
cube6 = [12, 18, 42, 48, 80, 90]
cuList.append(cube6)
anomalousValue = [0.15, 0.05,
                  0.05, 0.15,
                  0.15, 0.05,]
colorValue = [myColor.colorGroup1[0].hex, myColor.colorGroup1[-1].hex,
                myColor.colorGroup1[0].hex, myColor.colorGroup1[-1].hex,
                myColor.colorGroup1[-1].hex, myColor.colorGroup1[0].hex,]
for id in range(4):
    chiTrue[cuList[id][0]:cuList[id][1],
            cuList[id][2]:cuList[id][3],
            cuList[id][4]:cuList[id][5]] = anomalousValue[id]
    print(f'obj: Z:{zCoord[cuList[id][0]], zCoord[cuList[id][1]]},Y:{yCoord[cuList[id][2]],yCoord[cuList[id][3]]},X:{xCoord[cuList[id][4]],xCoord[cuList[id][5]]}')

##############################################################
#生成系统并赋予初始的磁化率
sysEMI = homoEMI.cyEMI(xCoord,yCoord,zCoord,
                    offsetX = offsetX,offsetY = offsetY,offsetZ=offsetZ,
                    configration =configration,
                    sourceI = 1.0,
                    sourceArea =1.0,
                    sourceFreq =9000,
                    airSigma = 1e-8)
sysEMI.setChiTotal(chiTrue)
sysEMI.setSourceLoc(sLocx,sLocy,sLocz)
sysEMI.setZeroZone(-0.5*tunnelSizeY, 0.5*tunnelSizeY, 5-0.5*tunnelSizeZ, 5+0.5*tunnelSizeZ)
bgEMI = homoEMI.cyEMI(xCoord,yCoord,zCoord,
                    offsetX = offsetX,offsetY = offsetY,offsetZ=offsetZ,
                    configration =configration,
                    sourceI = 1.0,
                    sourceArea =1.0,
                    sourceFreq =9000,
                    airSigma = 1e-8)
bgEMI.setChiTotal(chiTrue*0+0.1)
bgEMI.setSourceLoc(sLocx,sLocy,sLocz)
bgEMI.setZeroZone(-0.5*tunnelSizeY, 0.5*tunnelSizeY, 5-0.5*tunnelSizeZ, 5+0.5*tunnelSizeZ)

##############################################################
#正演，获得正演数据
sysEMI.runPredIP()
bgEMI.runPredIP()
outIP = np.real(sysEMI.getPreDataIP())
##############################################################
#反演的部分，设置数据
obsData = sysEMI.getPreDataIP()
bgData = bgEMI.getPreDataIP()
subData = obsData-bgData
noise = 1.0+np.random.random(np.shape(obsData))*0.0-0.00
IPdata = subData*noise
OPdata = subData*0.0
sysEMI.setObsData(subData, OPdata)
##############################################################
#反演的部分，设置数据
maxFreqNum = 150
calaNUM = 21
saveBgIP = bgEMI.getPreDataIP()
saveIP = sysEMI.getPreDataIP()
saveChiTrue = chiTrue
saveChiInvList = []
lambdaXYZ = np.logspace(np.log10(0.01), np.log10(10), calaNUM)
for idx in range(calaNUM):
    print(f'开始反演: {(idx+1)}/{calaNUM}')
    lamdaY=lambdaZ=2.5
    lambdaX = 7.0
    sysEMI.setLambda(lambdaX,lambdaXYZ[idx], lambdaXYZ[idx], 1.0)
    t1 = time.time()
    sysEMI.invertionIP(0, maxFreqNum)
    # invModel = sysEMI.getInvModChi()
    saveChiInvList.append(sysEMI.getInvModChi())
    t2=time.time()
    print('     反演耗时: %.4f s' % ((t2-t1)))
    np.savez(saveDataName, lambdaXYZ=lambdaXYZ, saveBgIP=saveBgIP, saveIP=saveIP, saveChiTrue=saveChiTrue,saveChiInvList=saveChiInvList, allow_pickle=True)

np.savez(saveDataName, lambdaXYZ=lambdaXYZ, saveBgIP=saveBgIP, saveIP=saveIP, saveChiTrue=saveChiTrue,saveChiInvList=saveChiInvList, allow_pickle=True)

##############################################################
#绘制正演曲线图
print("绘制图6...")
os.system('python '+ runFig6File)
print("     完成绘制图6")

##############################################################
#
# os.system('python '+ os.path.split(os.path.realpath(__file__))[0]+'/exp31_round2.py')