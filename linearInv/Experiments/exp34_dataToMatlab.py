import sys,os
sys.path.append(".")
import time
import numpy as np
import myColor
from turtle import color
import module.moduleTunnel.lineEMI as homoEMI

saveDataName ='exp34Data/exp34Data.npz'
saveDataName = os.path.split(os.path.realpath(__file__))[0]+'/'+saveDataName

toMatlabTrueMod = 'exp34Data/exp34trueMod.csv'
toMatlabTrueMod = os.path.split(os.path.realpath(__file__))[0]+'/'+toMatlabTrueMod
toMatlabInvMod = 'exp34Data/exp34InvMod.csv'
toMatlabInvMod = os.path.split(os.path.realpath(__file__))[0]+'/'+toMatlabInvMod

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
xSize = 101
ySize = 40
zSize = 40
np.savetxt(toMatlabInvMod, np.real(invMod).reshape((xSize*(ySize)*(zSize),-1)), delimiter = ',')
np.savetxt(toMatlabTrueMod, np.real(saveChiTrue).reshape((xSize*(ySize)*(zSize),-1)), delimiter = ',')