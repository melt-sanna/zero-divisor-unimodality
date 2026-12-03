# 文献核查：双截点与带标记循环（2026-12-02）

## 结论和检索边界

在本次有针对性的公开检索中，**未找到**与“任意有限平衡有向多重图，删去至多两个顶点后无有向圈，其电路分拆数按圈数对数凹”完全同述或明显蕴含它的已发表定理；也未找到下述任意异质独立标记版本的完整同述。这个结论只表示检索缺口，不是首创性证明。检索覆盖 circuit partition / directed feedback vertex set / Eulerian digraph / log-concavity；permutation cycles / marked elements / rencontres / rook / r-Stirling / alpha-permanent / strongly Rayleigh / reliability。相关文献中有非常接近的已有特例和工具，不宜称整个研究方向新颖。

**对象辨析：** 对均匀排列 σ 和与其独立的标记集 M，项目里的 G(x) 统计的是 σ 中**完全不含标记元素的循环数**，并非把标记元素固定点禁止、再统计所有循环，也不是所有循环均须避开标记。给定 |M|=t，闭式是 t! / b! × ∏_{i=t}^{b-1}(x+i)。其中 t=0 是普通排列循环；t=b 时恒为 1。一般异质独立标记得到 G；其普通系数的对数凹与连续支撑才是对应待审断言。特别地，b=2、p₁=p₂=1/2 时 G=(x²+3x+4)/8，非实根，所以不能直接套用一元实根蕴含对数凹。

## 已核对的一手来源与范围

1. Arratia–Bollobás–Sorkin, [The Interlace Polynomial of a Graph](https://arxiv.org/pdf/math/0209045), 第 20 页附近，提出弱欧拉图及有向图电路分拆数的单峰猜想。其陈述针对一般图，结论是单峰；所检部分没有给出反馈顶点集至多二的上述对数凹定理。该猜想原文是问题来源，并不验证当前证明。
2. Borcea–Brändén–Liggett, [Negative Dependence and the Geometry of Polynomials](https://arxiv.org/abs/0707.2340), §4.4，证明强 Rayleigh 性在部分对称化下保持。这正是路径颜色交换步骤的可用现成工具；它控制标记数的稳定性，并不自动证明 G 的循环计数系数对数凹，尤其 G 可非实根。
3. Bóna–Mező, [Real Zeros and Partitions without Singleton Blocks](https://arxiv.org/pdf/0705.2734), 引言式 (1)–(2)，记录 Canfield 和 Brenti 的定理：所有循环长度均大于 r 的排列，按循环总数计数多项式实根；r=1 是完全错排，r=0 是普通 Stirling 第一类。它统计的是受循环长度限制的排列，不是随机标记下未触及标记的循环数，因此不是异质标记定理。文中 r-derangement 的 r 指最短循环长度；另一文献 [The r-derangement numbers](https://arxiv.org/abs/1803.04529) 的 r 是要求特殊元素位于不同循环，名称相同但含义不同。
4. Bender–Canfield, [Log-Concavity and Related Properties of the Cycle Index Polynomials](https://mathweb.ucsd.edu/~ebender/reprints/93.pdf), 定理 1–2，证明循环指标在一定周期长度权重下随排列大小 n 的不等式；其“marked permutation”给循环配置标记，与此处独立标记元素不同。它比较的是 n 方向，不能不经额外推导就当作固定 b 时循环数系数方向的结论。
5. Le Jan–Lemaire, [Markovian loop clusters on graphs](https://www.imo.universite-paris-saclay.fr/~yves.le-jan/pdfs/coalloops.pdf), 附录 A，给出按排列循环数加权的 α-permanent 表达式；零对角版本排除不动点。它提供可检索的相关表述，但该定义本身不蕴含这里的对数凹性；普通 α-permanent 按所有循环统一计权，而 G 按是否触及标记区分循环。

## 进一步复核方向与限制

Rook / rencontres 常针对禁位置和固定点数量；网络 reliability 常按存活边或连通事件计数：与本题的随机标记循环统计量不同。以这些术语做了定向检索，本次没有定位到直接覆盖异质独立标记结论的一手定理；这不排除可以通过额外变换导出。应继续追查固定大小标记集、带类型的 cycle index、occupancy/coloured permutations 以及对上述引文的后续引用；发表前还需 MathSciNet、zbMATH 和全文引文追踪。本文仅作文献对照，未审计本地证明或 Lean 形式化，也未断言一般 ABS58 已解决。
