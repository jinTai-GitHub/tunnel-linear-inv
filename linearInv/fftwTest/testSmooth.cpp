#include <iostream>
#include <complex>    /* Standard Library of Complex Numbers */
#include "/opt/fftw/include/fftw3.h"
#include <Eigen/Dense>  /*线性代数库，编译参数：   -I /usr/include/eigen3/    */
#include <Eigen/Core>
#include <algorithm> //找最大值和最小值
#define matSize 6
typedef std::complex<double> COMPLEX128_t;
typedef double testType;

int main(){
    Eigen::Matrix<testType, Eigen::Dynamic, Eigen::Dynamic, Eigen::RowMajor> matSmooth_LtL = Eigen::MatrixXd::Zero(matSize-1,matSize);
    for(size_t idrow=0; idrow<matSize-1;++idrow){//没有最后一行
        matSmooth_LtL(idrow,idrow) = 1.0;
        matSmooth_LtL(idrow,idrow+1) = -1.0;
    }
    std::cout<<matSmooth_LtL<<std::endl;
    std::cout<<"=============================="<<std::endl;
    std::cout<<"=============================="<<std::endl;
    matSmooth_LtL = matSmooth_LtL.transpose()*matSmooth_LtL;
    std::cout<<matSmooth_LtL<<std::endl;
}