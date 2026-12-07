/*
测试二维傅里叶变换已经逆变换的使用
二维傅里叶变换把矩阵作为周期矩阵！！！！！！！！！
*/
#include <complex>//cpp complex
#include "/opt/fftw/include/fftw3.h"
#include <iostream>
typedef std::complex<double> COMPLEX128_t;
#define ROWS 5
#define COLS 5
int reviseID(int id, int& max){
    if(id<0){
        return reviseID(id+max, max);
    }
    return id%max;
}
void conv2d(COMPLEX128_t *mat1, int row_1, int col_1,
        COMPLEX128_t *mat2, int row_2, int col_2,
        COMPLEX128_t *outMat, int row_o, int col_o){
            COMPLEX128_t fxm_yn;
            COMPLEX128_t hm_n;
            for(int idx=0; idx<row_o; ++idx){
                for(int idy=0; idy<col_o; ++idy){
                    *(outMat+idx*row_o+idy) =0.0;
                    for(int idm=0; idm<row_2; ++idm){
                        for(int idn=0; idn<col_2; ++idn){
                            
                            if(idx-idm<0  or idy-idn<0 or idx-idm>row_1 or idy-idn>col_1){
                                fxm_yn = 0.0;
                            }else {
                                fxm_yn = *(mat1+ (idx-idm)*col_1+ (idy-idn));
                            }
                            // fxm_yn = *(mat1+ reviseID(idx-idm, row_1)*col_1+ reviseID(idy-idn, col_1));
                            hm_n = *(mat2+idm*col_2+idn);
                            *(outMat+idx*col_2+idy)+=fxm_yn*hm_n;
                        }//endfor
                    }//end SUM
                }//endfor
            }//endfor
        }//endFun

// }
void matDot(COMPLEX128_t* mat1, COMPLEX128_t* mat2, COMPLEX128_t *outMat, size_t rowN, size_t colN){
    size_t Num = rowN*colN;
    for(size_t ide=0; ide<Num; ++ide){
        *(outMat+ide)=(*(mat1+ide))* (*(mat2+ide))/ ((double)Num);
    }
}
void printMat(COMPLEX128_t *mat, size_t rowN, size_t colN){
    /**/
    for(size_t idy=0; idy<rowN;++idy){
        for(size_t idx=0; idx<colN; ++idx){
            std::cout<<*(mat+idy*colN+idx)<<" ";
        }
        std::cout<<std::endl;
    }
    std::cout<<std::endl;
}
int main(){
    std::cout<<"hello world"<<std::endl;
    int rowN = ROWS;
    int colN = COLS;
    double divValue = (double) ROWS*COLS;
    COMPLEX128_t mat1_t[ROWS][COLS]={
        {1,2,3,0,0},{2,3,4,0,0},{3,4,5,0,0},{0,0,0,0,0},{0,0,0,0,0}
    };
    COMPLEX128_t convMat[ROWS][COLS]={
        {1,1,1,0,0},{1,1,1,0,0},{1,1,1,0,0},{0,0,0,0,0},{0,0,0,0,0}
        // {1,2,3},{2,3,4},{3,4,5}
    };


    COMPLEX128_t mat1_freq[ROWS][COLS];
    COMPLEX128_t convMat_freq[ROWS][COLS];

    COMPLEX128_t conv_freq[ROWS][COLS];
    COMPLEX128_t conv_t[ROWS][COLS];

    COMPLEX128_t conv_T[ROWS][COLS];

    fftw_plan planA = fftw_plan_dft_2d( rowN,  colN,
                reinterpret_cast<fftw_complex*>(&mat1_t[0][0]),
                reinterpret_cast<fftw_complex*>(&mat1_freq[0][0]),
                FFTW_FORWARD,// sign, can be either FFTW_FORWARD (-1) or FFTW_BACKWARD (+1)
                FFTW_ESTIMATE);// FFTW_ESTIMATE. FFTW_MEASURE
    fftw_plan planB = fftw_plan_dft_2d( rowN,  colN,
                reinterpret_cast<fftw_complex*>(&convMat[0][0]),
                reinterpret_cast<fftw_complex*>(&convMat_freq[0][0]),
                FFTW_FORWARD,// sign, can be either FFTW_FORWARD (-1) or FFTW_BACKWARD (+1)
                FFTW_ESTIMATE);// FFTW_ESTIMATE. FFTW_MEASURE

    fftw_plan planC = fftw_plan_dft_2d(rowN,colN,
                reinterpret_cast<fftw_complex*>(&conv_freq[0][0]),
                reinterpret_cast<fftw_complex*>(&conv_t[0][0]),
                FFTW_BACKWARD,FFTW_ESTIMATE);

    fftw_execute(planA);
    fftw_execute(planB);
    matDot((COMPLEX128_t*) mat1_freq, (COMPLEX128_t*) convMat_freq, (COMPLEX128_t*) conv_freq, ROWS, COLS);
    fftw_execute(planC);

    conv2d((COMPLEX128_t*)mat1_t,ROWS,COLS,
    (COMPLEX128_t*)convMat,ROWS,COLS,
    (COMPLEX128_t*)conv_T,ROWS,COLS);

    printMat((COMPLEX128_t*)mat1_t,ROWS,COLS);
    printMat((COMPLEX128_t*)conv_T,ROWS,COLS);
    printMat((COMPLEX128_t*)conv_t,ROWS,COLS);

    return 0;
}