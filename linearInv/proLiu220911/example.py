from cProfile import label
import sys
sys.path.append(".") 
import numpy as np
import time 
import cSolve as cSolve#导入cSolve.so
import cEdgeFEM as cyfem
CompareFlag = False
filePrint=open("./proLiu220911/cySystemPrint.txt","w+")
xyCoord = np.array([
        -1419.58780477, -1058.95392946,  -791.81772553 , -593.93905595,
    -447.36226366 , -338.78686197 , -258.3606385,   -198.78565815,
    -154.65604307 , -121.96743931 ,  -97.75365875 ,  -79.817525,
    -66.5315   ,    -56.69   ,      -49.4  ,        -40.,
    -36.     ,      -32.    ,       -28.  ,         -24.,
    -20.      ,     -16.    ,       -12.  ,          -8.,
        -4.     ,        0.    ,         4.  ,           8.,
        12.     ,       16.    ,        20.  ,          24.,
        28.      ,      32.     ,       36.   ,         40.,
        49.4     ,      56.69     ,     66.5315  ,      79.817525,
        97.75365875 ,  121.96743931,   154.65604307 ,  198.78565815,
    258.3606385  ,  338.78686197 ,  447.36226366  , 593.93905595,
    791.81772553 , 1058.95392946,  1419.58780477],dtype=np.double)
zCoord =  np.array([
        -1419.58780477 ,-1058.95392946,  -791.81772553,  -593.93905595,
    -447.36226366 , -338.78686197 , -258.3606385   ,-198.78565815,
    -154.65604307 , -121.96743931,   -97.75365875 ,  -79.817525,
    -66.5315 ,      -56.69  ,       -49.4   ,       -40.,
    -36.    ,       -32.       ,    -28.     ,      -24.,
    -20.       ,    -16.   ,        -12.,            -8.,
        -4.     ,        0.      ,       4.      ,       8.,
        12.      ,      16.     ,       20.   ,         24.,
        28.       ,     32.     ,       36.      ,      40.,
        44.      ,      53.4 ,          60.69,          70.5315,
        83.817525   ,  101.75365875  , 125.96743931,   158.65604307,
    202.78565815  , 262.3606385 ,   342.78686197 ,  451.36226366,
    597.93905595  , 795.81772553 , 1062.95392946,  1423.58780477],dtype=np.double)

print("xyCoordLen:%3d" %np.size(xyCoord),file=filePrint,flush=True)
print("zCoordLen:%3d" %np.size(zCoord),file=filePrint,flush=True)

duraCount = 0
print("duration_",duraCount,file=filePrint,flush=True)
duraCount+=1
t1 = time.time()
sourceI = 1.0*100
sourceArea = np.pi*0.05*0.05
sourceFreq =1000
airSigma = 1e-8
groundSigma =1e-2
sourceLoc = np.array([0.0, 0.0, -30.], dtype=np.double)
aimPt = np.array([14.0, 0, -30.],dtype=np.double)
src = [sourceLoc[0], sourceLoc[1], sourceLoc[2], 0, 90]
rec = [aimPt[0], aimPt[1], aimPt[2], 0, 90]

sys_cy = cyfem.cySystem(xyCoord,xyCoord,zCoord,sourceLoc, sourceI=sourceI, sourceArea=sourceArea, sourceFreq=sourceFreq, airSigma=airSigma,groundSigma=groundSigma)
print('halfSpace Model: ',file=filePrint,flush=True)
print('     Source Location: ', sourceLoc,file=filePrint,flush=True)
print('     receiver Location: ', aimPt,file=filePrint,flush=True)
print('     sourceI: ', sourceI,file=filePrint,flush=True)
print('     sourceArea: ', sourceArea,file=filePrint,flush=True)
print('     sourceFreq: ', sourceFreq,file=filePrint,flush=True)
print('     airSigma: ', airSigma,file=filePrint,flush=True)
print('     groundSigma: ', groundSigma,file=filePrint,flush=True)
# sys_cy.assignSigma(0.1,
#                     xyCoord[0], xyCoord[-1],
#                     xyCoord[0], xyCoord[-1],
#                     zCoord[18], zCoord[19])
t2 = time.time()
print('产生系统 耗时: %.4f ms' % ((t2-t1)*1000),file=filePrint,flush=True)


print("duration_",duraCount,file=filePrint,flush=True)
duraCount+=1
t1 = time.time()
sys_cy.clac_system_matrix_VMD()
t2 = time.time()
print('计算 系统矩阵右端项 耗时: %.4f s' % ((t2-t1)),file=filePrint,flush=True)

print("duration_",duraCount,file=filePrint,flush=True)
duraCount+=1
t1 = time.time()
triplet__rows,triplet__cols,triplet_elemsReal,triplet_elemsImag = sys_cy.get_UpperMatrix_triplet()
rhs_elemsReal,rhs_elemsImag = sys_cy.get_rhs_values()
EsData = cSolve.cSolve(triplet__rows, triplet__cols,
                        triplet_elemsReal,triplet_elemsImag,
                        rhs_elemsReal,rhs_elemsImag)
sys_cy.distributeEs_FromRhs(rhs_elemsReal,rhs_elemsImag)
t2 = time.time()
print('MUMPS求解 耗时: %.4f s' % ((t2-t1)),file=filePrint,flush=True)


print("duration_",duraCount,file=filePrint,flush=True)
duraCount+=1
t1 = time.time()
cy_aimHs_halfspace = sys_cy.getHsField_greenIntgral(aimPt,-800,800,-800,800,0,800)
#cy_aimHs_halfspace = sys_cy.getHsField_greenIntgral(aimPt,10,20,10,20,10,30)
t2 = time.time()
print('格林函数积分求测点场值 耗时: %.4f s' % ((t2-t1)),file=filePrint,flush=True)
priField = sys_cy.getField_Hp(aimPt)
totalField = priField+cy_aimHs_halfspace



import empymod
moment = 100*np.pi*0.05**2
print(f'moment = {moment}')
depth = [0.]
res = [1e8, 1e2]
mpermH = mpermV = [1, 1]
Ht= empymod.loop(src, rec, depth, res, freqtime=1000, strength=moment, mrec=True, verb=1, mpermH = mpermH, mpermV =mpermV)
Hp= empymod.loop(src, rec, depth=depth, res=[1e8,1e8], freqtime=1000, strength=moment, mrec=True, verb=1, mpermH = mpermH, mpermV =mpermV)

print(f'总场True: {Ht}', file=filePrint,flush=True)
print(f'总场Mine: {totalField[2]}', file=filePrint,flush=True)

print(f'一次场True: {Hp}', file=filePrint,flush=True)
print(f'一次场Mine: {priField[2]}', file=filePrint,flush=True)

print(f'二次场True: {Ht-Hp}', file=filePrint,flush=True)
print(f'二次场Mine: {cy_aimHs_halfspace[2]}', file=filePrint,flush=True)