# 在一个完整窗口处分开

将 $i+j+1$ 个指定窗口按左边 $i$ 个、中间 1 个、右边 $j$ 个分开。以下恒等式同时保留原始整数、边界和所有发生次数，适合分析高阶 Hankel 行列式的正负。

设 $\alpha=a+1,\ \beta=b+1$，$X,Y,Z$ 是相互独立的单位速率 Gamma 变量，形状分别为 $\alpha,\beta,g$。用[端点秩递推](RESULT.md)的 $u_i(t)$ 定义齐次多项式

$$
P_i(x,y)=\sum_t u_i^{a,b}(t)\frac{x^{di-t}y^t}{(di-t)!\,t!},\quad
Q_j(x,y)=\sum_t u_j^{b,a}(t)\frac{x^{dj-t}y^t}{(dj-t)!\,t!}.
$$

两者零下标都取常数 1。则

$$
m_{i+j}=\mathbb E[P_i(X,Y+Z)\,Q_j(Y,X+Z)].
$$

证明采用顺序多面体的初等体积分解。在 $[0,L]$ 上给同一偏序所有顶点配坐标，其保序体积是线性扩张数乘以 $L^n/n!$，因为各严格次序单形等体积。再对 $L\ge0$ 以 $e^{-L}dL$ 积分，就恢复线性扩张数。在中间链的两个端点坐标之间、下端点之前及上端点之后分别留出长度 $z,x,y$（故 $L=x+z+y$）。中间窗口其余坐标的保序体积为 $x^az^{g-1}y^b/(a!(g-1)!b!)$。左臂在其共享点之下有 $di-t$ 个坐标，在其上有 $t$ 个，条件体积恰是 $P_i(x,y+z)$。右臂反转次序并交换 $a,b$，给 $Q_j(y,x+z)$。两臂余下的位置互不重叠，条件体积相乘，三个间距的密度给出上述独立 Gamma 变量。所有积分均为非负有限和。

**角度变量有负的谱值。** 令 $S=X+Y+Z,\ U=X/S,\ V=Y/S$，并记 $p_i(u)=P_i(u,1-u),\ q_j(v)=Q_j(v,1-v)$。$S$ 与 $(U,V)$ 独立，$(U,V,1-U-V)$ 服从参数 $(\alpha,\beta,g)$ 的 Dirichlet 分布。于是

$$
m_{i+j}=(K+1)_{d(i+j)}\,\mathbb E[p_i(U)q_j(V)],
$$

其中 $(h)_k=h(h+1)\cdots(h+k-1)$。在 $U,V$ 各自的 beta 边缘分布下取首项为正的正交归一 Jacobi 多项式。用 $\widehat p_{i,k},\widehat q_{j,k}$ 表示相应展开系数，得到有限和

$$
\mathbb E[p_i(U)q_j(V)]
=\sum_{k=0}^{\min(di,dj)}(-1)^k
 \sqrt{\frac{(\alpha)_k(\beta)_k}{(\alpha+g)_k(\beta+g)_k}}\,
 \widehat p_{i,k}\widehat q_{j,k}.
$$

直接推导如下。给定 $U=u$，有 $V=(1-u)B$，其中 $B$ 服从 $\mathrm{Beta}(\beta,g)$。条件均值算子保留“次数至多 $k$”的过滤，在首一 $k$ 次多项式上的最高次系数为 $(-1)^k(\beta)_k/(\beta+g)_k$。反向条件均值算子是其伴随，最高系数由交换 $\alpha,\beta$ 得出。不同次的正交多项式因而在交叉期望下正交；同次系数的平方等于两个最高系数之积，符号由正的首项归一确定。此计算是经典 Dirichlet–Jacobi 方法的一种直接应用。[Griffiths–Spanò 关于 Dirichlet 正交核的论文](https://arxiv.org/abs/1003.5131)

特别地，角度协方差的绝对值至多是两函数标准差之积乘 $\sqrt{\alpha\beta/((\alpha+g)(\beta+g))}$，因为上式各阶绝对乘子递减。在 $\alpha=\beta$ 时，对一次中心化函数 $f(u)=u-\mathbb E U$ 有 $\mathbb E[f(U)f(V)]<0$。这精确解释了去掉径向阶乘因子后、把角度核当作任意多项式上的正内积的路线为何失败。原命题只使用一列指定的 $p_i,q_j$，且须恢复 $(K+1)_{d(i+j)}$，上述负值没有给出原矩阵的负子式。

## 独立复算

从项目根目录运行 `python stage-50/combinatorics/overlap-one/central-split.py`，实际输出为 `central-window identities 720`。脚本以有理数系数计算左右臂条件体积，展开后逐项作 Gamma 积分，再与整条覆盖的体积比较。范围为 $0\le a,b\le2$、$1\le g\le5$、$0\le i,j\le3$。恒等式的一般证明见上文。[校验程序](central-split.py)
