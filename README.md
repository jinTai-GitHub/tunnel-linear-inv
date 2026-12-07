# tunnel-linear-inv

**巷道 / 全空间电磁感应（EMI）三维线性近似正演与反演——对应 *Tunnelling and Underground Space
Technology* (2024) 论文的代码。**

巷道观测空间受限，三维反演困难。本项目把便携式频率域环–环电磁感应（EMI）测量推广到全空间：
将全空间 IP 响应分离为三部分，用**一维傅里叶变换**加速三维正演，再对磁异常体做三维反演成像。

## 论文

Li, J., J. Liu, W. Liu, R. Guo, K. Du, and R. Liu, 2024, 3-D imaging of whole-space environments with
electromagnetic induction sensors based on linear approximation: ***Tunnelling and Underground Space
Technology***, 147, 105708. doi:[10.1016/j.tust.2024.105708](https://doi.org/10.1016/j.tust.2024.105708)

同一套线性近似框架在其它环境下的实现，见姊妹仓库：

- [tunnelSigma](https://github.com/jinTai-GitHub/tunnelSigma) — 钻孔 / 井下（*Geophysics* 2026）
- [surface-emi-linear](https://github.com/jinTai-GitHub/surface-emi-linear) — 浅地表
- [tunnel-gravity](https://github.com/jinTai-GitHub/tunnel-gravity) — 重力场推广

## 结构

```text
module/                 C++ 数值核心（Cython 暴露给 Python）
  moduleTunnel/         lineEMI —— 巷道（一维约束）全空间响应
  halfSpaceEMI/         半空间 EMI 响应
  subModule/halfSpaceField/  层状/半空间背景场
inverseMethod/          三维反演方法
pymodule/               Python 侧封装
pythonVoxel/            体素模型与网格
Experiments/            论文算例脚本（exp31 / exp33 / exp34）
pyFigures/              出图脚本
runExamples/            运行示例
EigenTest/ fftwTest/ loggi...  早期 C++ 单元测试与练习（保留作历史）
```

`Experiments/exp34_multiPara.py` 是多参数（电导率 + 磁化率）算例；`exp33_*` 是正演切片与 L 曲线；
`exp31_round2_plotFig4.py` 对应论文插图。

## 构建

C++ 部分经 Cython 编译为 Python 扩展。各子模块目录下有 `setup.py`：

```bash
cd module/<子模块>
python setup.py build_ext --inplace
```

依赖：Eigen3、FFTW3、MUMPS（稀疏直接求解）以及 `Cython` / `eigency`。

⚠️ **`setup.py` 里写的是作者当年的本机绝对路径**（如 `/opt/fftw`、`/opt/Libs_jintai/...`），
必须按你的环境修改后才能编译。

## 先看哪几个文件

1. `module/moduleTunnel/lineEMI.pyx` — 巷道响应的 Python 入口与接口签名；
2. `module/moduleTunnel/` 下的手写 `.cpp/.h` — 正演内核（`.pyx` 同名 `.cpp` 是 Cython 生成物，
   已从仓库移除，编译时自动生成）；
3. `inverseMethod/` — 三维反演流程；
4. `Experiments/exp34_multiPara.py` — 一个完整的多参数算例。

## 状态说明

**归档的研究代码，已不再维护。** 写于数年前，作者早已转向其它代码库。

- 数值部分是可信的：它产出过已发表的结果（见上）；
- 但**构建与运行环境已经漂移**——依赖路径、编译器版本、Cython 版本都需要按当前机器重新适配。
  今天想把它跑起来，大概率需要借助 AI 逐条梳理构建错误；
- 没有测试套件，没有 issue 支持，不保证能直接复现论文里的图；
- 保留了当年的 notebook 与脚本（已剥离输出），用于说明当时的实验流程。

如果你的目的是"看清楚怎么算的"，源码够用；如果你的目的是"拿来就能跑"，请预期需要自己动手。

## License

MIT
