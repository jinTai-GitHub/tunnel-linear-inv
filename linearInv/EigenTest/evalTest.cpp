#include <iostream>
#include <Eigen/Core>
#include <Eigen/Dense>
#include<vector>
#include<complex>
using namespace std;
using namespace Eigen;
typedef std::complex<double> COMPLEX128_t;
/*
Eigen 一定不要执行： G = G.transpose()* G; //!!!!!!!!!!!!!!!!!!!!!!!!!!
而要：G = G.transpose()* G;
*/
int main()
{
    Matrix<double, 1,3, RowMajor> test1 = Eigen::MatrixXd::Random(1,3);
    Eigen::Matrix<double, Eigen::Dynamic, Eigen::Dynamic, Eigen::RowMajor> Imat = Eigen::MatrixXd::Identity(3,3);
    test1<<1.5,2.5,5.5;
    std::cout<<"-------test1\n"<<test1<<std::endl;
    Matrix<double, 3,3> test2 = test1.transpose()*test1;
    std::cout<<"-------test2\n"<<test2<<std::endl;
    std::cout<<"-------test2_det\n"<<test2.determinant()<<std::endl;
    std::cout<<"-------check __\n"<<test2*test2.inverse()<<std::endl;
    std::cout<<"-------check __\n"<<test2*test2.ldlt().solve(Imat)<<std::endl;

    Matrix<double, 3,1> test3 = test2.ldlt().solve(Imat)*test1.transpose();
    std::cout<<"-------test3_T\n"<<test3.transpose()<<std::endl;

    std::cout<<"-------test1*test3=sigma_a =1\n"<<test1*test3<<std::endl;
    Array3d x,y;
    x<< 1,2,3;
    y<< 3,2,1;
    std::cout<<"-------x/y\n"<<x/y<<std::endl;
    return 0;
}