#define EIGEN_USE_MKL_ALL
#define EIGEN_VECTORIZE_SSE4_2
#include <unsupported/Eigen/MatrixFunctions>
#include <iostream>
#include <Eigen/Dense>
#include <Eigen/Core>
#include <Eigen/Sparse>
#include <time.h>
#include <chrono>
#include <random>
using namespace std;
using namespace Eigen;
void genSmoothMatrixDy(Eigen::Map<Eigen::MatrixXd> mat, int* newIDs, bool* isZeroElem, size_t rowSize, size_t matSize){
    //y方向是数组连续的元素做差
    // this->matSmoothDy_LtL = Eigen::MatrixXd::Zero(matSize-1, matSize);
    Eigen::SparseMatrix<double, Eigen::RowMajor> spMat;
    spMat.resize(rowSize-1, matSize);
    // assign data
    for(size_t idrow=0; idrow<rowSize-1;++idrow){//没有最后一行
        if(!isZeroElem[idrow]){/*这列元素不为空*/
            spMat.coeffRef(idrow,newIDs[idrow]) += 1.0;
        }
        if(!isZeroElem[idrow+1]){/*下列元素不为空*/
            spMat.coeffRef(idrow,newIDs[idrow+1]) += -1.0;
        }     
    }
    //L**2=> LTL
    mat.resize(matSize,matSize);
    std::cout<<Eigen::MatrixXd(spMat)<<std::endl;
    mat = Eigen::MatrixXd(Eigen::SparseMatrix<double, Eigen::RowMajor>(spMat.transpose())*spMat);
}


int main()
{
    size_t rowSize= 6;
    std::random_device rd;
    std::default_random_engine eng(rd());
    std::uniform_int_distribution<int> distr(0, 1.0);
    bool* isZeroElem = new bool[rowSize]();
    int* newIDs= new int[rowSize]();
    size_t matNewSize = 0;
    for(size_t idx=0; idx<rowSize;++idx){
        if(distr(eng)> 0.5){
            newIDs[idx] = matNewSize;
            isZeroElem[idx] = false;
            matNewSize++;
        }else{
            isZeroElem[idx] = true;
        }
    }
    clock_t st, et;
    Eigen::MatrixXd LtL(matNewSize,matNewSize);
    // st = clock();
    genSmoothMatrixDy(Eigen::Map<Eigen::MatrixXd>(&LtL(0), matNewSize, matNewSize),newIDs,isZeroElem,rowSize, matNewSize);
    et =clock();
    cout<<"    matrix gen:"<<matNewSize<<"; time = "<<1000*double(et-st)/CLOCKS_PER_SEC<<"ms"<<endl;  //输出时间（单位：ｓ）
    std::cout<<LtL<<std::endl;
    st = clock();
    LtL.pow(0.5);
    et =clock();
    cout<<"    matrix pow: time = "<<1000*double(et-st)/CLOCKS_PER_SEC<<"ms"<<endl;  //输出时间（单位：ｓ）
    // std::cout<<LtL<<std::endl;

    // std::cout<<LtL.pow(0.5)<<std::endl;
    return 1;

}