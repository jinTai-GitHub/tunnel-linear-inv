#include <iostream>
#include <complex>    /* Standard Library of Complex Numbers */
#include "/opt/fftw/include/fftw3.h"
#include <Eigen/Dense>  /*线性代数库，编译参数：   -I /usr/include/eigen3/    */
#include <Eigen/Core>
#include <algorithm> //找最大值和最小值
typedef std::complex<double> COMPLEX128_t;

int main(){
    size_t lenx=5;
    size_t leny=5;
    COMPLEX128_t* test01 = new COMPLEX128_t[lenx*leny]();
    COMPLEX128_t* test02 = new COMPLEX128_t[lenx*leny]();
    COMPLEX128_t* test01_re = new COMPLEX128_t[lenx*leny]();
    for(size_t idx=0; idx<lenx;++idx){
        for(size_t idy=0; idy<leny;++idy){
            test01[idy*lenx+idx]=idx+idy;
        }
    }
    Eigen::Map<Eigen::Matrix<COMPLEX128_t, Eigen::Dynamic, Eigen::Dynamic, Eigen::RowMajor>> Gtest01(test01,leny, lenx);
    std::cout<<"模型矩阵：\n"<<Gtest01<<std::endl;

    COMPLEX128_t* s1 = new COMPLEX128_t[lenx]();//filled zero
    COMPLEX128_t* s2 = new COMPLEX128_t[lenx]();//filled zero
    // assign data to obsExtend
    s1[0]=1;
    s1[1]=-1;
    // gen Dirac func in freq domain
    fftw_plan planA = fftw_plan_dft_1d(lenx,
                        reinterpret_cast<fftw_complex*> (&s1[0]), reinterpret_cast<fftw_complex*> (&s2[0]),
                        FFTW_FORWARD,
                        FFTW_ESTIMATE);// FFTW_ESTIMATE. FFTW_MEASURE


    fftw_plan planB = fftw_plan_dft_2d(leny,lenx,
                reinterpret_cast<fftw_complex*>(&test01[0]),
                reinterpret_cast<fftw_complex*>(&test02[0]),
                FFTW_FORWARD,FFTW_ESTIMATE);
    fftw_plan planC = fftw_plan_dft_2d(leny,lenx,
                reinterpret_cast<fftw_complex*>(&test02[0]),
                reinterpret_cast<fftw_complex*>(&test01_re[0]),
                FFTW_BACKWARD,FFTW_ESTIMATE);
    fftw_execute(planA);
    fftw_execute(planB);
    for(size_t idx=0; idx<lenx;++idx){
        for(size_t idy=0; idy<leny;++idy){
            test02[idy*lenx+idx]=test02[idy*lenx+idx]*s2[idy];
        }
    }
    fftw_execute(planC);
    Eigen::Map<Eigen::Matrix<COMPLEX128_t, Eigen::Dynamic, Eigen::Dynamic, Eigen::RowMajor>> Gtest02(test01_re,leny, lenx);
    std::cout<<"模型矩阵：\n"<<Gtest02/lenx/leny<<std::endl;
}