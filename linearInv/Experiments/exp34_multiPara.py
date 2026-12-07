import sys,os
sys.path.append(".")
import time
import numpy as np
import myColor
from turtle import color
import module.moduleTunnel.lineEMI as homoEMI

saveDataName ='exp34Data/exp34Data_del.npz'
saveDataName = os.path.split(os.path.realpath(__file__))[0]+'/'+saveDataName

toMatlabTrueMod = 'exp34trueMod.csv'
toMatlabTrueMod = os.path.split(os.path.realpath(__file__))[0]+'/'+toMatlabTrueMod
toMatlabInvMod = 'exp34InvMod.csv'
toMatlabInvMod = os.path.split(os.path.realpath(__file__))[0]+'/'+toMatlabInvMod
# runFigFile = 'exp31_plotDataVer1_IPC.py'
# runFigFile = os.path.split(os.path.realpath(__file__))[0]+'/'+runFigFile
print("start calculation...")

#网格参数
xSize = 101 #xSize 个单元
ySize = 40 #ySize 个单元
zSize = 40 #xSize 个单元
# 间隔 0.1m
xCoord = np.linspace(-15, 15, xSize) # 
yCoord = np.linspace(-15, 15, (ySize+1))
zCoord = np.linspace(-10, 20, (zSize+1))

zCoord2 = np.logspace(np.log10(10),np.log10(15),9)
zCoord1 = np.linspace(0, 10, 25)
zCoord = np.concatenate((-1*zCoord2[1:][::-1]+10, zCoord1, zCoord2[1:]))

yCoord1 = np.linspace(-5, 5, 25)
yCoord2 = np.logspace(np.log10(5),np.log10(10),9)
yCoord = np.concatenate((-1*yCoord2[1:][::-1], yCoord1, yCoord2[1:]))
print(f"gridNum z:{np.size(zCoord)}, y:{np.size(yCoord)}, x:{np.size(xCoord)} ")


#调节测线装置配置
#装置参数
lineNum = 32# 20 上下, 20左右
lineGroupNum= 4
channelSize = 4
configration = np.zeros((lineNum, channelSize), dtype= np.uint64)
configration[0:int(lineNum/2), [1,3]]=1 # 前半为水平 13 PREPx
configration[int(lineNum/2):lineNum, [0,2]]=2 #后半为垂直 02 HCP
configration[int(lineNum/2):lineNum, [1,3 ]]=3 #后半为垂直 13 PREPx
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
cube1 = [17, 23, 28, 32, 35, 45]
cuList.append(cube1)
cube2 = [17, 23, 28, 32, 55, 65]
cuList.append(cube2)
# 上边的
cube3 = [8, 12, 17, 23, 35, 45]
cuList.append(cube3)
cube4 = [8, 12, 17, 23, 55, 65]
cuList.append(cube4)
#角落的
cube5 = [8, 12, 28, 32, 35, 45]
cuList.append(cube5)
cube6 = [8, 12, 28, 32, 55, 65]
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
    # print(f'obj: Z:{zCoord[cuList[id][0]], zCoord[cuList[id][1]]},Y:{yCoord[cuList[id][2]],yCoord[cuList[id][3]]},X:{xCoord[cuList[id][4]],xCoord[cuList[id][5]]}')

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
print("正演并获取数据完成")
##############################################################
#反演的部分，设置数据
maxFreqNum = 1
# maxFreqNum = 2
maxLoop = 20
calaNUM = 21
saveBgIP = bgEMI.getPreDataIP()
saveIP = sysEMI.getPreDataIP()
saveChiTrue = chiTrue
saveChiInvList = []

betaArr = np.zeros(xSize, dtype=np.float64)+20
axArr = np.zeros(xSize, dtype=np.float64)+20
ayArr = np.zeros(xSize, dtype=np.float64)+20
azArr = np.zeros(xSize, dtype=np.float64)+20

axLog = np.zeros((xSize,maxLoop), dtype=np.float64)
ayLog = np.zeros((xSize,maxLoop), dtype=np.float64)
azLog = np.zeros((xSize,maxLoop), dtype=np.float64)

sysEMI.setError(c_error=1.0, omega_error=0.5, epsilon_error=1e-10, delta_error=1e-15)
print("开始多因子反演:")
t1 = time.time()
# sysEMI.invertionIP(0,2)
betaArr, axArr, ayArr, azArr, alphaLogs, betaLogs = sysEMI.inversionIP_multiPara(betaArr, axArr, ayArr, azArr,maxLoop, 0, maxFreqNum)
axLog = alphaLogs[:,:,0]
ayLog = alphaLogs[:,:,1]
azLog = alphaLogs[:,:,2]
t2=time.time()
print('     反演耗时: %.4f s' % ((t2-t1)))
invMod = sysEMI.getInvModChi()
sysEMI.setChiTotal(invMod)#设置invMod, 看看正演数据是怎样的
sysEMI.runPredIP()
predIP = np.real(sysEMI.getPreDataIP())
np.savez(saveDataName, 
        betaArr=betaArr, axArr=axArr, ayArr=ayArr,azArr=azArr,
        betaLogs=betaLogs, axLog=axLog, ayLog=ayLog, azLog=azLog,
        xCoord=xCoord,yCoord=yCoord,zCoord=zCoord,
        saveBgIP=saveBgIP,
        saveIP=saveIP,
        predIP = predIP,
        saveChiTrue=saveChiTrue,
        invMod = invMod,
        allow_pickle=True)
# np.savetxt(toMatlabInvMod, invMod.reshape((xSize*(ySize)*(zSize),-1)), delimiter = ',')
# np.savetxt(toMatlabTrueMod, np.real(saveChiTrue).reshape((xSize*(ySize)*(zSize),-1)), delimiter = ',')
# print("axArr:\n", axArr)
# print("ayArr:\n", ayArr)
# print("azArr:\n", azArr)
# print("betaArr:\n", betaArr)
# print("axLog:\n",  alphaLogs[97,0:6,:])
##############################################################
#绘制正演曲线图
# print("绘制图6...")
# os.system('python '+ runFig6File)
# print("     完成绘制图6")
##############################################################
#
os.system('python '+ os.path.split(os.path.realpath(__file__))[0]+'/exp34_multiPara_plot.py')
os.system('python '+ os.path.split(os.path.realpath(__file__))[0]+'/exp34_multiPara_FigForward.py')
os.system('python '+ os.path.split(os.path.realpath(__file__))[0]+'/exp34_multi_invMod.py')