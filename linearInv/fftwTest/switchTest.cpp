#include <iostream>
using namespace std;

int main(){
    int a=8;
    switch (a)
    {
    case 1:
        cout<<"1单数"<<endl;
    case 3:
        cout<<"3单数"<<endl;
    case 5:
        cout<<"5单数"<<endl;
    case 7:
        cout<<"7单数"<<endl;
    case 9:
        cout<<"9单数"<<endl;
        break;
    case 2:
    case 4:
    case 6:
    case 8:
    case 10:
        cout<<"双数"<<endl;
    }
}
/*
    switch (this->configration[channel])
    {
    case linearInv::HCP:
    case linearInv::PERPX:
        break;
    case linearInv::WALL_HCP:
    case linearInv::WALL_PERPX:
        double yTemp=rela_y;
        rela_y = -1.0*rela_z;
        rela_z = yTemp;

        COMPLEX128_t TempValue=Ht[1];
        Ht[1] = Ht[2];
        Ht[2] = -1.0*TempValue;
        break;
    default:
        break;
    }


*/