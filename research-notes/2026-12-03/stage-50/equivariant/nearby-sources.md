# 邻近选题：均匀拟阵与等变不等式的原始题源核查

核查日期：2026-12-02。结论：GPY 的 survey 没有在普遍强等变猜想之后另立一个全均匀拟阵的对角 Kronecker 编号猜想；不过 Gao–Li–Xie–Yang–Zhang 的论文确实明确提出了三个关于均匀及 q-niform 拟阵的独立编号**强诱导**猜想，分别针对 P、Q 和普通 Z。它们不是本项目已有逆 Z 对角 Kronecker 证明的直接结论，是否能改造外幂方法尚未判断。以下列出明确出处，不把普遍猜想的特例改名成独立原题。

## 1. GPY survey：没有额外 uniform-only 编号

[《Kazhdan–Lusztig polynomials of matroids: a survey of results and conjectures》](https://arxiv.org/pdf/1611.07474) Definition 4.3 把强等变对数凹定义为对角张量积的表示非负；Conjecture 4.5 的原文是：“For any equivariant matroid W ↷ M, P_M^W(t) is strongly log concave.” 这是**普通 KL P 的全体拟阵**猜想。紧随的 §5.1 给出均匀拟阵的 Theorem 5.1、Corollary 5.2 及 Remarks 5.3–5.6，没有另立仅针对均匀拟阵的同一对角 Kronecker 猜想。文中“Conjecture 5.3(2)”是对 [GPY 2017 另一篇论文](https://doi.org/10.1016/j.jcta.2017.03.007) 的交叉引用；其 Conjecture 5.3(2) 也是针对所有等变拟阵，不是 survey 的独立 uniform 猜想。其 Remark 5.5 的 m,d≤15 是计算证据，不是全秩定理。

**现状变化：** 原普遍 P 的标量对数凹性已被 [Cheng–Liu](https://arxiv.org/abs/2607.24186) 的非单峰例否定，故取平凡群即可否定该普遍等变猜想；不能仅因普遍猜想被否就推断其 uniform 限制失败。survey Remark 5.5 讨论收缩后的标量根交错，是普遍 Conjecture 3.4 的均匀特例，不是一个单独列号的对角 Kronecker 问题；其 Q 只是 P 的变数变换，不是 inverse KL Q。

## 2. 三个实际独立编号的 uniform/q-niform 强诱导猜想

[Gao–Li–Xie–Yang–Zhang, arXiv v1 §4](https://arxiv.org/html/2307.10539v1) 记 U_(m,d) 为秩 d、地集大小 m+d 的均匀拟阵。下列每题同时包括自然 S_(m+d) 作用与有限域 q-niform 的自然 GL_(m+d)(F_q) 作用，要求全部 m≥0、d≥1、素数幂 q。强诱导是外张量后诱导到更大群的表示非负，与同群对角 Kronecker 张量积不同。

* **P：Conjecture 4.5（arXiv v1）**：两类等变 KL 多项式均 strongly inductively log-concave。论文 Theorem 4.4 证明相邻指标的 induced log-concavity，不等于强诱导全部 i≤j。作者说明已用 Sage 在 m,d≤15 检验；不是证明。可对照 [作者 PDF](https://cfc.nankai.edu.cn/_upload/article/files/fb/a2/df165b9441feb2b55824b980050a/22343efd-6b66-4b20-a752-395abf33a9ff.pdf)，该版改编号为 **Conjecture 4.6**。
* **inverse Q：Conjecture 4.10（arXiv v1）**：两类等变逆 KL 多项式均 strongly inductively log-concave；Theorem 4.8 只证明相邻 induced 版本，Remark 4.11 特别说明相邻不蕴含强诱导。原文给出 m,d≤15 的计算；[作者 PDF](https://cfc.nankai.edu.cn/_upload/article/files/fb/a2/df165b9441feb2b55824b980050a/22343efd-6b66-4b20-a752-395abf33a9ff.pdf) 编号为 **Conjecture 4.11**。Theorem 4.6 的均匀 Q 各系数是单个明确 Specht 模，属于固定形状、所有参数的显式测试靶，但并非本项目 Y 的外幂模型。
* **普通 Z：Conjecture 4.12（arXiv v1）**：两类等变 Z 多项式均 strongly inductively log-concave。[作者 PDF](https://cfc.nankai.edu.cn/_upload/article/files/fb/a2/df165b9441feb2b55824b980050a/22343efd-6b66-4b20-a752-395abf33a9ff.pdf) 编号为 **Conjecture 4.13**；该版 Theorems 4.14、4.16 分别处理 Boolean m=0 的所有秩和 m≥1 时 d≤5。作者算过 m,d≤15；不能表述为普遍已证。普通 Z 与 inverse Z Y 不同。

这里每个编号猜想的完整原题包含 S_n 和 GL 两个部分；只解决 S_n 不能直接宣称整个原题已解决，除非另证明文中 Comparison Theorem 在所需强不等式和全部参数上精确适用。作者区分 q 类和对称群类的诱导积与 Schur 正性；必须逐项核对。以上三题有限检索没有找到后续完整解决，但不保证未索引文章或更近成果；开展前应重新查引文及版本。

## 3. characteristic、Orlik–Solomon 与 gamma：已解或并非单独原题

[GPY Proposition 5.7 和 Remark 5.8](https://pages.uoregon.edu/njp/ekl.pdf) 已证明均匀拟阵自然对称群作用下的等变特征多项式相关对数凹；[Matherne–Miyata–Proudfoot–Ramos](https://jpmather.math.ncsu.edu/documents/elcrs.pdf) 进一步明确记录 **Orlik–Solomon A(M) 的强等变**版本在 uniform 已由 GPY 证明，并称其方法可证明 reduced B(M) 的 uniform 强等变版本。因此 Boolean/uniform 的对应外幂序列不应作为新开放题。Gao 等 Theorems 4.1–4.2 则证明 uniform 和 q-niform 的特征多项式强诱导版本。

[Equivariant gamma-positivity of matroid Chow rings](https://arxiv.org/html/2408.00745) Theorems 3.5 和 3.9 声称证明所有拟阵 Chow 与 augmented Chow 的等变 gamma-positivity，覆盖 uniform；其引用的原猜想因此不能作为尚待解决的 uniform gamma 目标。该文还讨论另一个 equivariant PF∞ 猜想，但本次没有核实其完整现状或外幂方法是否适用，不列为可交付候选。inverse Z 的 gamma-positivity 已在 U_(4,5) 失败，不可借用 Chow 结论。

## 实际优先顺序和证据界限

最接近“独立原题、精确编号”的备选是 Q 的 Conjecture 4.10/4.11，其显式 Specht 形状最紧凑；P 与 Z 的强诱导猜想也是真实原题，但其系数结构更复杂。当前没有推导或难度证明，不能声称外幂方法能解决任一题；本记录只做有限文献核查，不证明任何新定理，也不认定未见后续论文即拥有优先权。

## 追加查重：P 的 4.5 和普通 Z 的 4.12（2026-12-02）

**结论：未找到完整解决其中任何一题的直接套用，但新近斜 Schur 定理必须在后续查重中纳入。** [Le–Nguyen 2026, Theorem 1.2](https://arxiv.org/html/2608.13544v1) 声称斜 Schur 乘积的 LPP 型正性：将外、内分拆拼成同一向量，要求两边对应向量之和相等，且较平衡的向量位于原两端的 alcoved parallelepiped。它推广 [Speyer](https://arxiv.org/pdf/2601.05007v2) 的一般 Schur 定理，比仅查 2007 年原版 LPP 更强；本次未独立复核其论文证明。

**4.5 / 作者 PDF 4.6（P）**：[Gao 等 arXiv v1 Theorem 4.3、Conjecture 4.5](https://arxiv.org/html/2307.10539v1#S4.SS2) 的第 t 项是斜 Schur 函数，形状可写为 λ_t/μ_t，其中 λ_t=(m+d−2t,(d−2t+1)^t)、μ_t=((d−2t−1)^t)，越出长度按零补齐。直接将两端 t=i−1,j+1、中心 t=i,j 代入 Le–Nguyen 的斜分拆定理时，**必要的拼接分拆坐标和就可能失败**：取 d=8、i=1、j=2，外分拆第二行中心之和为 7+5=12，两端为 0+3=3，任意 m 不影响此差。因此这不是一个可直接逐形状套用的实例；Speyer 只处理普通分拆而非上述斜形状，亦没有直接套用的依据。不能排除换斜形状、Schur 展开分组、影子函数或其他非显然转换将其归约到已知定理。原文仅证相邻强度较弱的诱导对数凹，并将完整强诱导陈述列为猜想。

**4.12 / 作者 PDF 4.13（普通 Z）**：[同文 §4.4, 公式 (29)–(30)](https://arxiv.org/html/2307.10539v1#S4.SS4) 给出每个 Z 系数为若干斜 Schur 与单行 Schur 的乘积之和；所以待证差是多项乘积差，既有斜 Schur 两因子定理不允许直接把和当成单一斜 Schur，也不允许只检查每个加数的自身正性。具体硬点是跨求和项的系数配对/消去与中心对称索引；已有证明覆盖 Boolean m=0 的任意秩以及任意 m 的 d≤5（arXiv v1 Theorems 4.13、4.15；[作者 PDF](https://cfc.nankai.edu.cn/_upload/article/files/fb/a2/df165b9441feb2b55824b980050a/22343efd-6b66-4b20-a752-395abf33a9ff.pdf) 对应 4.14、4.16）。明确数值验证不是全秩证明。有限检索没有找到这两个编号猜想的后续完整解决或反例；不能把这一非命中当成未解决或首创的证明。

**重要边界：**这两个问题均是诱导意义，q-niform 与 S_n 两部分需同时处理或严格援引 comparison theorem；与 inverse Z Y 的对角 Kronecker 主任务不同。此筛查没有尝试构造新证明，也未改变当前题目。
