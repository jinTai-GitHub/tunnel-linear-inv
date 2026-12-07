/*
测试二维傅里叶变换已经逆变换的使用
*/
#include <complex>//cpp complex
#include "/opt/fftw/include/fftw3.h"
#include <iostream>
typedef std::complex<double> COMPLEX128_t;
#define ROWS 3
#define COLS 3
template<size_t Nz, size_t Ny, size_t Nx>
void my_func(double (&arr) [Nz][Ny][Nx]){
    std::cout<<arr[0][0][0]<<std::endl;
};
int main(){
    std::cout<<"hello world"<<std::endl;
    int rowN = ROWS;
    int colN = COLS;
    int signExp = -1;//傅里叶变换指数的符号
    COMPLEX128_t inMatrix[ROWS][COLS]={
        {1,2,3},{2,3,4},{3,4,5}
    };
    fftw_complex * in = reinterpret_cast<fftw_complex*>(&inMatrix[0][0]);//起始行 指针
    COMPLEX128_t outMatrix[ROWS][COLS];
    fftw_complex * out = reinterpret_cast<fftw_complex*>(&outMatrix[0][0]);
    fftw_plan planA = fftw_plan_dft_2d( rowN,  colN,
                in, out,
                FFTW_FORWARD,// sign, can be either FFTW_FORWARD (-1) or FFTW_BACKWARD (+1)
                FFTW_ESTIMATE);// FFTW_ESTIMATE. FFTW_MEASURE
    //赋值
    std::cout<<"========__in_=========="<<std::endl;
    for(int idx =0; idx<rowN;++idx){
        for(int idy =0;idy<colN; ++idy){
            
            // inMatrix[idx][idy].real(idx+idy);
            // inMatrix[idx][idy].imag(0.0);
            // }
            std::cout<<inMatrix[idx][idy];
        }
        std::cout<<std::endl;
    }
    fftw_execute(planA);
    std::cout<<"=========_out_========="<<std::endl;
    for(int idx =0; idx<rowN;++idx){
        for(int idy =0;idy<colN; ++idy){
            std::cout<<outMatrix[idx][idy];
        }
        std::cout<<std::endl;
    }
    fftw_destroy_plan(planA);
    fftw_complex * in2 = new fftw_complex[rowN*colN];
    fftw_plan planB = fftw_plan_dft_2d( rowN,  colN,
                out, in2,
                FFTW_BACKWARD,// sign, can be either FFTW_FORWARD (-1) or FFTW_BACKWARD (+1)
                FFTW_ESTIMATE);// FFTW_ESTIMATE. FFTW_MEASURE
    fftw_execute(planB);
    COMPLEX128_t *in_print = reinterpret_cast<COMPLEX128_t*>(in2);
    std::cout<<"=========_back_in_========="<<std::endl;
    double div_Value = (colN*rowN);//逆变换的结果需要除以矩阵大小！！！！！！！！！！！！！
    for(int idx =0; idx<rowN;++idx){
        for(int idy =0;idy<colN; ++idy){
            in_print[idx*colN+idy]/=div_Value;
            std::cout<<in_print[idx*colN+idy];
        }
        std::cout<<std::endl;
    }
    

    COMPLEX128_t freqMat2[ROWS][COLS];
    COMPLEX128_t inMat2[ROWS][COLS];
    for(size_t idy =0; idy<colN;++idy){
        for(size_t idx=0; idx<rowN; ++idx){
            freqMat2[idy][idx]= outMatrix[idy][idx]*outMatrix[idy][idx];
        }
    }
    fftw_plan planC = fftw_plan_dft_2d( rowN,  colN,
                reinterpret_cast<fftw_complex*>(&freqMat2[0][0]), 
                reinterpret_cast<fftw_complex*>(&inMat2[0][0]),
                FFTW_BACKWARD,// sign, can be either FFTW_FORWARD (-1) or FFTW_BACKWARD (+1)
                FFTW_ESTIMATE);// FFTW_ESTIMATE. FFTW_MEASURE
    fftw_execute(planC);
    std::cout<<"=========_back_in conv_========="<<std::endl;
    div_Value = (colN*rowN);//逆变换的结果需要除以矩阵大小！！！！！！！！！！！！！
    for(int idx =0; idx<rowN;++idx){
        for(int idy =0;idy<colN; ++idy){
            inMat2[idy][idx]/=div_Value;
            std::cout<<inMat2[idy][idx];
        }
        std::cout<<std::endl;
    }

    fftw_free(in2); //fftw_free(out);//(不需要吧)
    return 0;
}