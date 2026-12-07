#include <iostream>
#include "Eigen/Core"
#include<vector>
#include<complex>
using namespace std;
using namespace Eigen;
int main()
{
    MatrixXd test = MatrixXd::Random(2,3);
    cout << test <<endl;

    double* Mat = test.data();// eigen 矩阵转化为数组
    cout << *(Mat) <<endl;
    cout << *(Mat+1) <<endl;
    cout << *(Mat+2) <<endl;
    cout << *(Mat+3) <<endl;
    cout << *(Mat+4) <<endl;
    cout << *(Mat+5) <<endl;

    double array[6] = {1,2,3,4,5,6};
    MatrixXd test1 = Map<MatrixXd>(array, 3, 2); //默认是列优先,使用Map转化
    cout << "---test1\n" <<test1 << endl;

    MatrixXd test2 = test1.transpose();
    cout << "---test2\n" << test2 <<endl;

    Matrix<double, 2, 3, ColMajor> test3 = Map<MatrixXd>(array, 2, 3);
    cout << "---test3\n" << test3 <<endl;

    MatrixXd test4 = Map<Matrix<double, 2, 3, RowMajor>>(array);//使用 test4 ,test5比较好吧
    cout << "---test4\n"<< test4 <<endl;

    Map<Matrix<double, Dynamic, Dynamic, RowMajor>> test5(array,2,3);
    cout << "---test5\n" << test5 <<endl;

    Matrix<double, Dynamic, Dynamic, RowMajor> test6;
    test6 = Map<MatrixXd>(array, 3, 2);
    cout << "---test6\n" << test6 <<endl;

    Matrix<std::complex<double>, Dynamic, Dynamic, RowMajor> test7;
    std::complex<double> arrayComplex[6] ={1.,2.,3.,4.,5.,6.};
    test7 = Map<Matrix<std::complex<double>, Dynamic, Dynamic, RowMajor>>(arrayComplex, 3, 2);
    cout << "---test7\n" << test7 <<endl;
    test7(1,1) = 1+23I;
    cout << "---test7\n" << test7 <<endl;
    return 0;
}