#define EIGEN_USE_MKL_ALL
#define EIGEN_VECTORIZE_SSE4_2

#include <iostream>
#include <Eigen/Dense>
#include <Eigen/Core>
#include <Eigen/Sparse>
#include <time.h>
#include <chrono>

using namespace std;
using namespace Eigen;

int main()
{
    size_t matSize=10000;
    MatrixXd m1 = MatrixXd::Random(matSize, matSize);
    MatrixXd m2 = MatrixXd::Random(matSize, matSize);

    cout<<"begin product"<<endl;
    clock_t st,et;
    st = clock();
    MatrixXd p = m1 * m2;
    et =clock();
    cout<<"    matrix Size:"<<matSize<<"; time = "<<1000*double(et-st)/CLOCKS_PER_SEC<<"ms"<<endl;  //输出时间（单位：ｓ）
    return 1;

}
/*
 -L${MKLROOT}/lib/intel64 -Wl,--no-as-needed -lmkl_intel_ilp64 -lmkl_intel_thread -lmkl_core -lmkl_blacs_intelmpi_ilp64 -liomp5 -lpthread -lm -ldl
  
*/