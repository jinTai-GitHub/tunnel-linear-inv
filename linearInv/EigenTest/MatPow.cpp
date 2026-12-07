#include <unsupported/Eigen/MatrixFunctions>
#include <iostream>
 
int main()
{
  Eigen::Matrix4d A;
  A << 1,2,3,4,
        2,3,4,5,
        3,4,5,6,
        4,5,6,7;
  std::cout << A.pow(0.5) << std::endl;
  
  // The 1 makes eigenvalue 0 non-semisimple.
  A.coeffRef(0, 1) = 7;
 
  // This fails if EIGEN_NO_DEBUG is undefined.
    std::cout << A.pow(0.5) << std::endl;
    std::cout << A.pow(0.5)*A.pow(0.5) << std::endl;

  return 0;
}