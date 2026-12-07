#include<iostream>
#include<algorithm>
#include <complex>    /* Standard Library of Complex Numbers */
typedef std::complex<double> COMPLEX128_t;

int main(){
    double arr1[5] = {1.0,2.0,3.0,4.0,5.0 };
    // COMPLEX128_t arr2[3] ={1.0,2.0,3.0,4.0,5.0 }; //complex 无法比较大小
    double maxC = *std::max_element(arr1, arr1 + 5);
    std::cout<<maxC<<std::endl;
    return 0;
}