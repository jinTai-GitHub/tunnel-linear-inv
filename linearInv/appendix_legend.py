#=====================================
#Figure legend 这是一个子图的代码，要调整的
#=====================================
from matplotlib import lines
import matplotlib.pyplot as plt
from matplotlib import patches
#a. 定义线图例
# 方法1
line1 = lines.Line2D([0], [0], label='line1', marker='o', lw=2, c='green')
# 方法2，注意别丢逗号
line2,  = plt.plot([0], [0], label='line2', marker='X', lw=2, c='blue')
# b. 定义矩形图例
path1 = patches.Patch(color='red', label='patch')
# c. 定义散点图图
s1 = plt.scatter([0], [0], label='scatter', marker='+')
# d. 显示图例
handles = [line1, path1, line2, s1]
ax1 = plt.subplot2grid(shape=FigureShape, 
                       loc=(2,12), 
                        rowspan=1, 
                        colspan=2, )
ax1.legend(handles=handles, mode='expand', ncol=1,frameon=False, borderaxespad=0)
ax1.axis('off') # 去掉坐标刻度