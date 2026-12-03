# 固定分支核渐近单峰性：相近文献

**核查结论（2026 年 12 月 2 日）：** 在本次查到的一手论文与预印本中，没有找到直接覆盖[项目中的结论](bounded-kernel.md)的定理：固定分支核边数上界、各链长度比例可任意变化，重建无向四正则图的电路分拆系数最终单峰，并在文中指定的中心区域严格对数凹。没有找到不等于证明新颖；本记录也不是对该结论或证明的独立认证。

## 最接近的研究及差别

1. [Brijder–Hoogeboom，交错与 Tutte–Martin 多项式](https://rbrijder.win.tue.nl/chap_interlace_tutte_martin.pdf#page=2)明确用半边配对定义四正则无向图的全部三类转接，并把电路数分布与交错、多项式联系起来。这是对象和编码的直接先例；所核查章节不提供上述有界分支核的渐近单峰定理。尤其不要把只含两个定向相容转接的有向中间图—Tutte 公式当成三转接无向结论。
2. [Gross–Mansour–Tucker–Wang，2015](https://arxiv.org/abs/1407.6325)利用同步性和比值支配证明某些迭代双根拼接图的**亏格分布**对数凹。方法最接近“分块转移后控制系数形状”，但它计数曲面嵌入而不是本项目每个四度点三种配对；定理对部件分布有额外假设，也未直接覆盖多个细分长度任意失衡的固定核。
3. [Chen–Gross–Mansour–Tucker，梯形图生产矩阵](https://www.cs.columbia.edu/~gross/research/Ladder-Like%20CGMT%2015jun18-JACO.pdf)建立固定片段反复拼接的亏格多项式矩阵公式；[Gross 等，字符串操作与生产矩阵](https://www.cs.columbia.edu/~gross/research/StringOps-GKMT-AMC.pdf)给出更一般的递归嵌入计数框架。这说明有限边界状态及转移矩阵是既有方法，但两者的被计数对象、边界条件和单参数重复操作与本项目不同；矩阵表达本身也不保证单峰。
4. [梯形图序列的 Euler 亏格分布极限，2021](https://link.springer.com/content/pdf/10.1007/s10801-021-01014-0.pdf#page=15)研究一维梯形图族的极限，并将某些多长度星形梯子正态极限及从极限定理推出最终对数凹列为问题。它清楚显示“固定片段的渐近分布”“多长度均匀性”和“系数对数凹”是不同层次；其问题与本项目的无向电路分拆不是同一个统计量。
5. [Chen–Yang，2026 年预印本](https://arxiv.org/abs/2608.05584)证明轮图**亏格**多项式实根性，并据此得到对数凹、单峰和正态极限。这是较新的更强形状结论，但范围是轮图嵌入分布；不是任意固定接触核的电路分拆。类似地，[圆形梯子的亏格对数凹论文](https://www.cs.columbia.edu/~gross/research/LC-CL-CGM-Nachrichten-2may15.pdf)对应的是嵌入计数，而不是对同名图的无向转接多项式。

## 为什么正态极限不够

弱收敛只控制尺度约为 $\sqrt n$ 的累计质量，不控制相邻系数的细微差异。具体地，把二项分布的第 $k$ 项乘以 $1+\varepsilon(-1)^k$（固定 $0<\varepsilon<1$）再归一化，仍有相同中心极限定律，但中心附近奇偶项交替高低，因而反复出现局部谷，既非最终单峰，也不满足中心对数凹。即使有通常相对误差趋零的局部极限定理，也必须另行估计足够精细的相邻差分或二阶差分，不能仅凭曲线外形推出严格对数凹。

项目证明的潜在增量是对**任意链长比例的统一**中心二阶差分控制，以及两侧单调区间的衔接；[bounded-kernel.md](bounded-kernel.md)中的阈值为存在性，不是显式数值。其按 $n-s$ 有界转述还依赖剪边、消环和接触图重建步骤；不能仅由上述转移矩阵或 CLT 引用直接得到。检索词覆盖 circuit partition/Martin/Tutte–Martin、subdivision、bounded kernel、strip/transfer matrix、eventual unimodality、asymptotic normality、genus distribution；未穷尽旧手稿和未被索引的等价表述。
