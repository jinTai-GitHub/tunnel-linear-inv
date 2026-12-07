import numpy as np
cimport numpy as np #include_dirs=[numpy.get_include()],
np.import_array() #应该是说只要cimport numpy ,就加上这句

from libcpp cimport bool
from libcpp.complex cimport *
from libcpp.string cimport *
ctypedef double complex COMPLEX128_t #z这个竟然对应cpp complex
cdef extern from "/home/jintai/proj/linearInv/module/subModule/hankel/filter.h":
    cdef:
        struct filter:##cpp code 里面一定要定义空初始函数filter(),定义两个，这里不用
            size_t len
            double* base
            double* j0
            double* j1
            filter(size_t d, double* baseIn,  double* j0In, double* j1In)
        filter anderson801_1982()
        filter kong61_2007()
        filter key201_2012()
cdef extern from "/home/jintai/proj/linearInv/proLiu220911/func.h":
    cdef:
        void elecField_VMD_dirZ(double *sourceLocPtr, size_t  sourceLocLen,
                        double *targetLocPtr, size_t  targetLocLen,
                        COMPLEX128_t *outFieldPtr_Ep, size_t  outFieldLen,
                        double sigma0, double iSource,
                        double sSource, double freqSource)
        void elecField_HMD_dirX(double *sourceLocPtr, size_t  sourceLocLen,
                        double *targetLocPtr, size_t  targetLocLen,
                        COMPLEX128_t *outFieldPtr_Ep, size_t  outFieldLen,
                        double sigma0, double iSource,
                        double sSource, double freqSource)
        void magField_VMD_dirZ(double *sourceLocPtr, size_t  sourceLocLen,
                        double *targetLocPtr, size_t  targetLocLen,
                        COMPLEX128_t *outFieldPtr_Hp, size_t  outFieldLen,
                        double sigma0, double iSource,
                        double sSource, double freqSource)
        void magField_HMD_dirX(double *sourceLocPtr, size_t  sourceLocLen,
                        double *targetLocPtr, size_t  targetLocLen,
                        COMPLEX128_t *outFieldPtr_Hp, size_t  outFieldLen,
                        double sigma0, double iSource,
                        double sSource, double freqSource)
cdef extern from "/home/jintai/proj/linearInv/module/subModule/halfSpaceField/halfSpace.h":
    cdef:
        void HVMDlayer(double *sourceLocPtr, size_t  sourceLocLen,double *targetLocPtr, size_t  targetLocLen, COMPLEX128_t* outF, filter& filt, double& freq, double& sourceI, double& sourceS, double* sigmaLayerd, double* layerHeight, size_t layerNum)
        void EVMDlayer(double *sourceLocPtr, size_t  sourceLocLen,double *targetLocPtr, size_t  targetLocLen, COMPLEX128_t* outF, filter& filt, double& freq, double& sourceI, double& sourceS, double* sigmaLayerd, double* layerHeight, size_t layerNum)
        void HVMDlayerWithMu(double *sourceLocPtr, size_t  sourceLocLen,double *targetLocPtr, size_t  targetLocLen, COMPLEX128_t* outF, filter& filt, double& freq, double& sourceI, double& sourceS, double* sigmaLayerd, double* murLayerd, double* layerHeight, size_t layerNum)
def priE_VMD(np.ndarray[double] sourceLoc,
            np.ndarray[double] targetLoc,
            double sigma0, double sourceI, double sourceArea, double sourceN, double sourceFreq):
    cdef np.ndarray[double, ndim=1, mode="c"] c_sourceLoc = np.ascontiguousarray(sourceLoc)
    cdef np.ndarray[double, ndim=1, mode="c"] c_targetLoc = np.ascontiguousarray(targetLoc)
    cdef np.ndarray[np.complex128_t, ndim=1, mode="c"] outField = np.zeros(3,dtype= np.complex128)
    elecField_VMD_dirZ(<double *> &c_sourceLoc[0], 3,
                        <double *> &c_targetLoc[0], 3,
                        <COMPLEX128_t *> &outField[0], np.size(outField),
                        sigma0, sourceI, sourceArea*sourceN, sourceFreq)
    return outField
def priH_VMD(np.ndarray[double] sourceLoc,
            np.ndarray[double] targetLoc,
            double sigma0, double sourceI, double sourceArea, double sourceN, double sourceFreq):
    cdef np.ndarray[double, ndim=1, mode="c"] c_sourceLoc = np.ascontiguousarray(sourceLoc)
    cdef np.ndarray[double, ndim=1, mode="c"] c_targetLoc = np.ascontiguousarray(targetLoc)
    cdef np.ndarray[np.complex128_t, ndim=1, mode="c"] outField = np.zeros(3,dtype= np.complex128)
    magField_VMD_dirZ(<double *> &c_sourceLoc[0], 3,
                        <double *> &c_targetLoc[0], 3,
                        <COMPLEX128_t *> &outField[0], np.size(outField),
                        sigma0, sourceI, sourceArea*sourceN, sourceFreq)
    return outField
def priE_HMDx(np.ndarray[double] sourceLoc,
            np.ndarray[double] targetLoc,
            double sigma0, double sourceI, double sourceArea, double sourceN, double sourceFreq):
    cdef np.ndarray[double, ndim=1, mode="c"] c_sourceLoc = np.ascontiguousarray(sourceLoc)
    cdef np.ndarray[double, ndim=1, mode="c"] c_targetLoc = np.ascontiguousarray(targetLoc)
    cdef np.ndarray[np.complex128_t, ndim=1, mode="c"] outField = np.zeros(3,dtype= np.complex128)
    elecField_HMD_dirX(<double *> &c_sourceLoc[0], 3,
                        <double *> &c_targetLoc[0], 3,
                        <COMPLEX128_t *> &outField[0], np.size(outField),
                        sigma0, sourceI, sourceArea*sourceN, sourceFreq)
    return outField
def priH_HMDx(np.ndarray[double] sourceLoc,
            np.ndarray[double] targetLoc,
            double sigma0, double sourceI, double sourceArea, double sourceN, double sourceFreq):
    cdef np.ndarray[double, ndim=1, mode="c"] c_sourceLoc = np.ascontiguousarray(sourceLoc)
    cdef np.ndarray[double, ndim=1, mode="c"] c_targetLoc = np.ascontiguousarray(targetLoc)
    cdef np.ndarray[np.complex128_t, ndim=1, mode="c"] outField = np.zeros(3,dtype= np.complex128)
    magField_HMD_dirX(<double *> &c_sourceLoc[0], 3,
                        <double *> &c_targetLoc[0], 3,
                        <COMPLEX128_t *> &outField[0], np.size(outField),
                        sigma0, sourceI, sourceArea*sourceN, sourceFreq)
    return outField
def priE_VMDLayer(np.ndarray[double] sourceLoc,
            np.ndarray[double] targetLoc,
            np.ndarray[double] sigmaLayer, np.ndarray[double] layerThickness,
            double sourceI, double sourceArea, double sourceN, double sourceFreq):
    cdef np.ndarray[double, ndim=1, mode="c"] c_sourceLoc = np.ascontiguousarray(sourceLoc)
    cdef np.ndarray[double, ndim=1, mode="c"] c_targetLoc = np.ascontiguousarray(targetLoc)
    cdef np.ndarray[double, ndim=1, mode="c"] c_sigmaLayer = np.ascontiguousarray(sigmaLayer)
    cdef np.ndarray[double, ndim=1, mode="c"] c_layerThickness = np.ascontiguousarray(layerThickness)
    cdef np.ndarray[np.complex128_t, ndim=1, mode="c"] outField = np.zeros(3,dtype= np.complex128)
    cdef filter filt01 = key201_2012()
    cdef double sourceSN= sourceArea*sourceN
    EVMDlayer(<double *> &c_sourceLoc[0], 3,
                <double *> &c_targetLoc[0], 3,
                <COMPLEX128_t *> &outField[0],filt01,sourceFreq,sourceI,sourceSN, <double *> &c_sigmaLayer[0], <double *> &c_layerThickness[0],np.size(c_sigmaLayer))
    return outField
def priH_VMDLayer(np.ndarray[double] sourceLoc,
            np.ndarray[double] targetLoc,
            np.ndarray[double] sigmaLayer, np.ndarray[double] layerThickness,
            double sourceI, double sourceArea, double sourceN, double sourceFreq):
    cdef np.ndarray[double, ndim=1, mode="c"] c_sourceLoc = np.ascontiguousarray(sourceLoc)
    cdef np.ndarray[double, ndim=1, mode="c"] c_targetLoc = np.ascontiguousarray(targetLoc)
    cdef np.ndarray[double, ndim=1, mode="c"] c_sigmaLayer = np.ascontiguousarray(sigmaLayer)
    cdef np.ndarray[double, ndim=1, mode="c"] c_layerThickness = np.ascontiguousarray(layerThickness)
    cdef np.ndarray[np.complex128_t, ndim=1, mode="c"] outField = np.zeros(3,dtype= np.complex128)
    cdef filter filt01 = key201_2012()
    cdef double sourceSN= sourceArea*sourceN
    HVMDlayer(<double *> &c_sourceLoc[0], 3,
                <double *> &c_targetLoc[0], 3,
                <COMPLEX128_t *> &outField[0], filt01, sourceFreq, sourceI, sourceSN,
                <double *> &c_sigmaLayer[0], <double *> &c_layerThickness[0],np.size(c_sigmaLayer))
    return outField
def priH_VMDLayerWithMu(np.ndarray[double] sourceLoc,
            np.ndarray[double] targetLoc,
            np.ndarray[double] sigmaLayer,
            np.ndarray[double] murLayerd, np.ndarray[double] layerThickness,
            double sourceI, double sourceArea, double sourceN, double sourceFreq):
    cdef np.ndarray[double, ndim=1, mode="c"] c_sourceLoc = np.ascontiguousarray(sourceLoc)
    cdef np.ndarray[double, ndim=1, mode="c"] c_targetLoc = np.ascontiguousarray(targetLoc)
    cdef np.ndarray[double, ndim=1, mode="c"] c_sigmaLayer = np.ascontiguousarray(sigmaLayer)
    cdef np.ndarray[double, ndim=1, mode="c"] c_murLayer = np.ascontiguousarray(murLayerd)
    cdef np.ndarray[double, ndim=1, mode="c"] c_layerThickness = np.ascontiguousarray(layerThickness)
    cdef np.ndarray[np.complex128_t, ndim=1, mode="c"] outField = np.zeros(3,dtype= np.complex128)
    cdef filter filt01 = key201_2012()
    cdef double sourceSN= sourceArea*sourceN
    HVMDlayerWithMu(<double *> &c_sourceLoc[0], 3,
                <double *> &c_targetLoc[0], 3,
                <COMPLEX128_t *> &outField[0], filt01, sourceFreq, sourceI, sourceSN,
                <double *> &c_sigmaLayer[0], <double *> &c_murLayer[0], <double *> &c_layerThickness[0],np.size(c_sigmaLayer))
    return outField