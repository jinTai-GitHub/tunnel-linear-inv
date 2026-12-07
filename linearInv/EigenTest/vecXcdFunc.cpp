#include <iostream>
#include <Eigen/Dense>
#include <Eigen/Core>

using namespace std;
using namespace Eigen;

void func(Eigen::Map<Eigen::MatrixXd> vec){
    std::cout<<vec.transpose()<<std::endl;
}
int main()
{
    MatrixXf A = MatrixXf::Random(3, 2);
    cout << "Here is the matrix A:\n" << A << endl;
    VectorXf b = VectorXf::Random(3);
    cout << "Here is the right hand side b:\n" << b << endl;
//    cout << "The least-squares solution is:\n"
//         << A.bdcSvd(Eigen::ComputeThinU | Eigen::ComputeThinV).solve(b) << endl;
    MatrixXd cMat = MatrixXd::Random(3,4);
    std::cout<<cMat<<std::endl;
    int array[12];
    for(int i = 0; i < 12; ++i) array[i] = i;
    std::cout<<Eigen::Map<MatrixXi, 0, Eigen::InnerStride<2> >(array,2,3)<<std::endl;
    double dArr[12];    
    for(int i = 0; i < 12; ++i) dArr[i] = i*1.0;
    std::cout<<&cMat(0,0)<<std::endl;
    Eigen::MatrixXd Amat = MatrixXd::Random(3,4);
    std::cout<<Eigen::Map<Eigen::MatrixXd>(&cMat(0), 4, 3)<<std::endl;
    return 0;
}