# Overlap-one Stieltjes moment：文献核查

核查日期：2026-12-03。结论：目前检索未发现直接证明或反驳原文猜想 10.6 的一般定理；这只是有范围的检索结论，不是全球优先权证明。原论文已有大块严格证明，新工作必须避开这些范围。arXiv 记录当日显示只有 v1（2026-11-09），本次检索未发现独立勘误或直接解决一般情形的后续论文。

## 精确对象与等价命题

[Part II, arXiv:2611.12829v1，定义 2.1、猜想 10.6](https://arxiv.org/html/2611.12829v1)：对于 K≥2，π∈S_K，j≥1，Nπ¹(j) 数排列 σ∈S_{1+j(K−1)}，其从 1+t(K−1), 0≤t<j 开始的长度 K 窗口均与 π 同序。允许额外出现。定义 a_r=Nπ¹(r+1)，故 a_0=1。猜想是所有这样的 (a_r) 均为 Stieltjes 矩序列，即存在 [0,∞) 上概率测度 μ，使得 a_r=∫x^r dμ。每个 pattern 的 overlap 1 自动 admissible。定时窗口计数并不要求 π 本身不可自重叠，也不排除额外出现。

等价地，对每个有限 n，两个实对称矩阵 (a_{i+j})_{0≤i,j≤n} 和 (a_{i+j+1})_{0≤i,j≤n} 都半正定；也等价于 Hankel 矩阵全非负。对非退化情形可用非负 Stieltjes 连分式，但退化情形要谨慎处理。有限阶检验只是必要证据，不能代替无限阶证明。[Bostan–Elvey Price–Guttmann–Maillard, Theorem 1](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v27i4p20)。

[Part I](https://arxiv.org/abs/2610.29846) 的 packing poset 对应定理给出 Nπ¹(j) 等于 j 条长度 K 链按相邻窗口的共同顶点粘合后得到的偏序的线性扩张数；重叠为一时，排列内部中间位置顺序不影响该粘合的抽象偏序，计数由 K 和首尾秩决定。图结构提供表示，不能自动推出 Hankel 半正定。

## 原文已证明范围

- Theorem 4.2：|π₁−π_K|=1，全部 K 已证明。
- Proposition 5.2：首或末位置取 1 或 K 已证明。π₁=1 时令 ℓ=K−π_K，有 Nπ¹(j)=∏_{i=0}^{j−1} binom(i(K−1)+ℓ,ℓ)，并通过独立 gamma 随机变量乘积给出表示；反转和值互补涵盖其他极值端点。
- Theorem 8.4 和 Corollary 8.5：|π₁−π_K|=2 的剩余非根情形，连同上述极值端点情况覆盖全部差二。原文的表示形如 E(YZ²)^r。
- Corollary 10.1 对 K≤4、全部 admissible overlap 成立；由上述范围还覆盖 K≤5 的全部 overlap-one：K=5 时若两端非极值，它们在 {2,3,4}，差至多 2。摘要所说长度五仅剩的 γ 序列不是 overlap-one 未解决例，不能误判。
- 原文 Theorem 6.2 的树偏序结论可能只对丢掉有限初始项后的序列有效；不能把尾部 Stieltjes 性倒推原序列 Stieltjes 性。

因此第一个可能未覆盖的参数为 K=6、端点秩 (2,5) 或 (5,2)，以及其后差≥3且两端均非极值的情况；是否存在其他特殊族已有证明仍需逐项查验。上述仅说明不属于列出的已证大类，并非独立证明每个此类例子皆未解决。

## 相近文献与覆盖边界

- [2023 Blitvić–Kammoun–Steingrímsson, A new perspective on positivity in (consecutive) permutation patterns](https://strathprints.strath.ac.uk/85045/7/Blitvi-etal-FPSAC-2023-Consecutive-ermutation-patterns-point-processes-and-moment-sequences.pdf) 已给 overlap-one 递推与部分乘积公式；提及 Duane–Remmel 和 Dotsenko–Khoroshkin 的首尾依赖结论，其对实际出现数的结论附带自相关为一等假设。首尾参数化不是普遍矩正性的证明。
- [Bostan 等，Stieltjes moment sequences for pattern-avoiding permutations](https://arxiv.org/abs/2001.00393)：研究不同参数的模式避免排列计数，并给通用矩判据。避免模式计数与规定窗口 packing 数不同，不能不构造明确逐项等式就直接套用。
- 标准 Young tableaux/广义 tableaux 通常等同某类特定形状偏序的线性扩张；本题偏序不自动落入可用的矩正性形状定理。有关 generalized urn 的搜索未找到可逐项覆盖上述端点参数及未归一化扩张数的定理；概率化或归一化后的矩序列也不能直接恢复原计数的 Stieltjes 性。此处为检索未命中，而非断言不存在任何相关定理。
- [Part II 摘要与提交历史](https://arxiv.org/abs/2611.12829)：明确区分相差一或二已证及一般猜想；v1 为当前 arXiv 所列唯一版本。检索精确编号、作者、猜想和 overlap one，未发现直接一般证明或勘误；非系统性引用数据库穷举。

## 评估依据

同一个重叠一偏序已见 Lee–Sah 的 $P_n^{m,a,b}$。其定理 1.4 给出线性扩张数对数的前两项及 $O(\log n)$ 余项，只给增长率，无法确定所有阶的 Hankel 子式。特殊树偏序的计数、正测度和归一化后的角度核是三个不同断言。Dirichlet 与正交 Jacobi 的对应已有文献；本项目给出了它对实际 Hankel 元素的拆分及负谱值，未把一般正交展开认作新颖性证据。[Lee–Sah 论文定理 1.4](https://www.mit.edu/~asah/papers/1807.04921.pdf) · [Griffiths–Spanò](https://arxiv.org/abs/1003.5131) · [固定生产矩阵等判据的查重](transfer-literature.md)

一般命题在 2026-11 原文中明确提出。在已查范围内未发现先例。覆盖所有 K 和全部 Hankel 阶的证明仍未得到。最小未覆盖族 K=6、(2,5) 的双端条件负平方具有独立的 Lean 算术证书，原命题的全称结论尚未经 Lean 核验。[算术证书的精确范围](endpoint-mixing.md)

## 随 K 增长的有限阶正性：查重补充（2026-12-03）

针对原始未归一化序列 a_r=Nπ¹(r+1)，要区别：统一常数 c>0、所有 K 和所有端点、直到 floor(c log K) 阶的普通及一次平移 Hankel 矩阵半正定；只覆盖固定族、只在大 K 成立、只看未平移矩阵或只看某几个行列式，都不是同一陈述。严格正定与半正定不可混淆：单调模式计数恒为 1，高阶行列式为 0。截断矩表示和选定矩阵正性之间还须明确奇偶截断长度及端点条件。

实际检索：cluster poset Hankel log Stieltjes；overlap one Hankel log positivity pattern packings；Lee Sah Hankel moment positivity；Blitvic Kammoun Steingrimsson Hankel log；pattern packing Hankel determinants asymptotic；cluster posets Laguerre Dirichlet moment Hankel；consecutive permutation Hankel Laguerre determinant；pattern packings truncated Stieltjes Hankel positivity。同时在 [BKS Part II 原文](https://arxiv.org/html/2611.12829v1) 内查找 log K、Laguerre、Dirichlet，并查看 [Pälvimäki 的 moments 文本](https://raw.githubusercontent.com/palvimaki/permutation-power-classes/frontier-v1.0.0/research/frontier/MOMENTS.md)。检索未找到对所有端点和所有 K 的上述对数阶统一保证；这只是有界查重结论，不能排除未被索引或换词表述的结果。

原文 Theorem 4.2、Proposition 5.2、Theorem 8.4 已对相应特殊端点族证明所有阶，自然更强；不能把这些族计作新结果。Pälvimäki 的 moments 文本证明的是特定其他 packing 家族、经指定起始索引平移的正性和有限原子表示，且文中有原始序列失败的不同 overlap 例子，不能直接推广为 overlap-one 全端点结果。[Lee–Sah 原文](https://arxiv.org/abs/1807.04921) 的渐近与 Dirichlet 积分比较以固定长度及端点、拷贝数趋大为主，不自动给出 K 统一、阶数随 K 增长的误差界；要引用该路线须补充对 K 和矩阵阶数均匀的显式常数。

## 端点条件化与固定转移矩阵的对照

BKS 命题 8.1 给出用于恢复原计数的主链积分。Fredholm 系数的主子式求积以及全非负矩阵谱的实非负性均有经典出处。后者针对固定的有序核，无法推出乘回阶乘后的条件序列为矩序列；已在原模式的双端条件量上得到严格反例。[BKS §8](https://arxiv.org/html/2611.12829v1#S8) · [Bornemann](https://arxiv.org/abs/0804.2543) · [Fallat–Johnson](https://academic.oup.com/princeton-scholarship-online/book/37322/chapter-abstract/331225889) · [反例适用范围](endpoint-mixing.md)

Młotkowski–Penson 的二项式矩分布正好给出单端、大间距极限所需的一个因子。其原定理不含本题有限间距的覆盖序列。紧归一化根增长率也可由 Lee–Sah 的同一偏序渐近公式推出；这里只用它确定候选支撑右端。有关移动偏序的行列式定理及三个备用组合数学问题的原文已另作检索。[二项式矩定理](https://arxiv.org/abs/1309.0595) · [Lee–Sah](https://arxiv.org/abs/1807.04921) · [本项目单端极限](one-end.md) · 备用题与后续文献
