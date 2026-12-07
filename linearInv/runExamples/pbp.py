# 作者：晓铭
# 链接：https://www.zhihu.com/question/38275426/answer/2675128635
# 来源：知乎
# 著作权归作者所有。商业转载请联系作者获得授权，非商业转载请注明出处。

import numpy as np
from numpy import *


a = [2, 7, 3, 2, 4, 1, 3, 9, 8]
for i in range(len(a)):  
    a[i]=complex(a[i])
A = matrix([[a[0], a[1], a[2]],
            [a[3], a[4], a[5]],
            [a[6], a[7], a[8]]])   #  矩阵A

print('A:\n', np.round(A,2), '\n')

a, P = np.linalg.eig(A)  # 计算特征值，特征向量

B = np.mat(np.diag(a))   # 由特征值制备B

print('P:\n', np.round(P,2), '\n') #保留两位
print('B:\n', np.round(B,2), '\n')


def f(x):   # 定义函数f(x)
    return e ** x


print('f(x):e ^ x\n')

B = np.mat(np.diag(f(a)))  # 由f(特征值),制备f(B)

print('f(B):\n', np.round(B,2), '\n')
print("f(A)=Pf(B)P-1:\n", np.round(P * B * P ** -1,2), '\n')