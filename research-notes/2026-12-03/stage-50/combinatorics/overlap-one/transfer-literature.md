# 转移矩阵与矩序列：文献核查

核查日期：2026-12-03。结论：检索到接近的生产矩阵、Eulerian、Riordan 和玻色子正规序定理，但没有找到直接覆盖本项目随时间变化的三项二项式核、并直接证明其行和为 Stieltjes 矩序列的现成定理。

## 代码指标与核

核对本目录 `hankel.py`：d=a+b+g，初始一份链后 n=d+1、状态 s=b；第 r 次追加从 r=0 开始，旧链共 r+1 份，此时 n=1+(r+1)d。令代码旧变量 t=s、新变量 t=s−i+b，则

T_{r,s,t}=binom((r+1)d−s+a,a) binom(g+b+s−t−1,g−1) binom(t,b),  b≤t≤s+b；其他为 0。

因此问题所给第一个二项式额外的 −b 不符合当前代码原始状态指标；只有在同时将状态平移并一致更改其他两项、初值和支撑后才能比较。这里当前首因子是 (r+1)d−s+a。初态 u_0=δ_b，u_{r+1}=u_r T_r，所需矩候选 m_r=∑_s u_r(s)。

## Sokal：准确可用的定理与断点

[Sokal, Total positivity of some polynomial matrices](https://discovery.ucl.ac.uk/id/eprint/10144793/1/Sokal2022_Article_TotalPositivityOfSomePolynomia.pdf), Theorems 2.9, 2.14：同一个行有限或列有限矩阵 P 在偏序交换环上全非负时，输出矩阵 O(P)_{n,k}=(P^n)_{0,k} 全非负；更强地，其第零列 ((P^n)_{0,0}) 的 Hankel 矩阵全非负。有限阶版本同样成立。关键证明以 P^{i+j}=P^i P^j 分解 Hankel，不适用于直接把 P^n 换成 T_0⋯T_{n−1}。

同文 Theorem 2.20：若输出阵明确属于 associated-subgroup exponential Riordan 数组 R[1,G]、对角可逆，且其固定生产矩阵 P 全非负，则所有行生成多项式在系数序下 Hankel 全非负，代入 x=1 得行和为 Stieltjes 矩序列。该文明确说明，对一般 TP 生产矩阵，行生成多项式的相应结论不自动成立。所需桥梁是给出 R[1,G] 表示及其 P 的全非负证明，不能只证明各 T_r 全非负。

本核分解 T_r = D_r B，D_r(s,s)=binom((r+1)d−s+a,a)，B(s,t)=binom(g+b+s−t−1,g−1)binom(t,b)，限于可达支撑。B 可视作由 Toeplitz 序列 h_k=binom(g+k−1,g−1)（k≥0，否则为 0）的平移子阵及非负列缩放构成。其生成函数 (1−z)^(−g) 是有限个几何序列生成函数的乘积；每个几何 Toeplitz 核全非负，Cauchy–Binet 故 B 全非负，各步 D_r B 在合法支撑也全非负。这个加强是对本核的直接推导，不是已知全局矩证明。

反例说明时间依赖的障碍：一维正数转移依次为 1,2,1，则行和为 1,1,2,2；所有单步矩阵均全非负，但 shifted Hankel 的 2 阶行列式 1·2−2²=−2。故单步 TP∞ 远不足以证明跨时间 Hankel TP∞。现有 `hankel-tp2.md` 利用额外单调性处理本具体序列的二阶，不能据此推广所有阶。

## 三角递推与多元 Eulerian

[Zhu, Stieltjes moment properties and continued fractions from combinatorial triangles](https://arxiv.org/abs/2007.14924)：研究 T_{n,k}=λ(a₀n+a₁k+a₂)T_{n−1,k}+(b₀n+b₁k+b₂)T_{n−1,k−1}+d(da₁−b₁)/λT_{n−1,k−2} 一类三项、参数满足文中各定理具体非负条件的递推，以 Jacobi 连分式证明若干行多项式的系数型矩正性。这里的核有从 s 到多个 t 的非局部跳转与高次时间因子；未建立可逆重标记、压缩或生成函数恒等式来满足该定理假设。

[Pétréolle–Sokal–Zhu, Lattice paths and branched continued fractions](https://arxiv.org/abs/1807.03271) 证明指定的 m-Stieltjes–Rogers 和 m-Jacobi–Rogers 多项式及相关多元 Eulerian 家族的系数型 Hankel 全非负；其对象具有特定有界步长、局部高度权重和路径定义。应用于本题须构造权重非负、权重与路径高度匹配的精确双射或生成函数等式；外观上有二项式或类似 Eulerian 并不足够。

[Zhu, Coefficientwise Hankel-total positivity of row-generating polynomials](https://arxiv.org/abs/2202.03793) 给多种特定生产矩阵及因式分解的充分条件，包括广义 Jacobi–Rogers、精细 Eulerian 等。各结论依赖文中指定生产矩阵的精确形状和权重的非负因式分解；本项目尚无符合条件的固定生产矩阵。

[Zhu, Total positivity from exponential Riordan arrays](https://arxiv.org/abs/2006.14485)：对文中指定的 exponential Riordan 家族给出三角阵及行生成函数的正性、某些三角卷积保持矩性质；需要先证明目标确实属于相应 Riordan 类型及满足各定理参数条件。

## 正规序与 Pólya urn

[Blasiak 等, Hierarchical Dobinski-type relations via substitution](https://arxiv.org/abs/quant-ph/0312202)：讨论 exp(λ(a†)^r a) 的正规序以及其广义 Bell 序列的特定指数生成函数复合，证明该特定构造中 Stieltjes 矩性质及 Dobinski 表达保持。该结论不是对任意时间依赖转移或任意 boson 算子的无条件定理；必须先构造算子正规序与本数列逐项相等，并检查表示测度非负。

Pólya urn 文献中，通常先指定抽球规则、替换矩阵、合法性及归一化，再研究计数或极限随机变量的矩；本次检索未找到一个现成 urn 定理能不经额外构造直接覆盖本项目**未归一化**行和。若用 urn，必须给出精确状态和权重相等关系，且不能把概率分布的归一化矩直接替换为本整数序列。

## 可以推进的证明任务

1. 先寻找保持逐项相等的固定矩阵 P 和正边界表示 m_r=(P^r)_{0,0}；如果只得到 e_b^T P^r 1，还需单独证明对应 Hankel 分解或将其转为第零列。
2. 尝试将 r 与 s 组合为扩展状态，构造固定 P，但必须严格验证扩展 P 全非负；简单加入时间计数不自动满足条件。
3. 尝试导出 m_r 的非负 Stieltjes 连分式，或匹配文献中的 branched-path 特定族；要证明全部高度的权重非负。
4. 对 Riordan 路线，先验证目标三角阵的列指数生成函数是否为 F(z)G(z)^k/k!，进一步检查 F=1 的 associated 子群与可逆对角；若失败，不可引用 Theorem 2.20。

均为可检验的候选路线，当前没有完成一般定理、测度表示或 Lean 验证。检索范围是上述原始论文与关键词搜索，不构成穷尽性新颖性证明。
