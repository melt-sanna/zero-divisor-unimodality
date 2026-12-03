# Vatter 猜想 2.6：查重、已知范围和精确方法

核查：2026-12-03。**文献检索尚未发现一般证明或反例，不等于证明不存在。** 多个相关结论是近期预印本的证明声称，不能自行等同于已被同行核实或 Lean 全部形式化。主攻建议先对照 2026 年两篇资料，避免把已有的单下降、bitonic 和至多六部件重做为新结果。

## 命题及版本

[Vatter, arXiv:2602.16355v3, Conjecture 2.6](https://arxiv.org/html/2602.16355v3#S2)：对每个 composition w，广义子词序下主下集按总权重计数的秩序列单峰。u=(u1,...,uk)≤w=(w1,...,wm) 当且仅当存在严格递增索引 i1<...<ik 使得 uj≤w_ij。每个**不同 composition 计一次**，不是把嵌入数相加；空 composition 的权重为 0。layered permutation 的主下集与该 composition 理想对应。原文记已验全部 weight ≤34，不是长度≤34；另一资料旧稿出现过不同措辞，应以此固定版本为准。

## 近期优先权及具体边界

- [Lizhong Chen, SSRN 7385218](https://papers.ssrn.com/sol3/Delivery.cfm/7385218.pdf?abstractid=7385218&mirid=1)，页面列明 2026-09-03 发布、10-06 修订。摘要报告：所有至多六部件的宿主均单峰；bitonic 且部件≤5、或其中一臂是单部件/全 1 时，秩序列从首次严格下降起 log-concave；单调宿主多项式乘积也 tail log-concave。数目不限，但有文中所述边界；这是预印本，检索工具未成功直接打开正文 PDF，以上依据 SSRN 抓取的摘要及下一篇独立引述，不能视为已审查全证明。严格的 tail log-concavity 若不存在内部零蕴含下降后不再回升，但不能误称整个序列 log-concave。
- [Yibo Zhang 和 Zhanhe Zhang, arXiv:2611.28619v2, Theorem 1.1](https://arxiv.org/html/2611.28619v2)：声称所有至多一个严格下降的宿主，以及所有 bitonic 宿主（弱升后弱降），均单峰；部件大小与部件数不限。此结果对这些类**单峰性**比 Chen 的部分结论覆盖更广，但不自动给出 Chen 所证明的更强 tail log-concavity。该文还引 [Zhanhe Zhang SSRN 7397439](https://ssrn.com/abstract=7397439) 的单下降子类。预印本应作为优先文献；其附录含有限 Lean 检查，正文明确区分形式化部分与数学证明，不能说全部定理已 Lean 验证。
- 一般宿主：上两篇并未声称解决完全一般的多下降非 bitonic 情形。关于至多两个下降，定向检索未见独立覆盖全部此类的可靠定理；但其中部分可能已经 bitonic 或≤6 部件，须逐个排除。对最大部件≤2（字母 {1,2}，任意排列），定向检索未找到完整覆盖该类的单独定理；不能将此当作严格新颖性结论。bitonic 二进制、单下降二进制、≤6 部件二进制均已覆盖，交替如 (2,1,2,1,2,1,2) 才越出上述三个充分条件，但仍可能被其他未检索成果覆盖。
- 更强通用半程结论：[2611.28619v2 Lemma 2.2](https://arxiv.org/html/2611.28619v2#S2) 给出总权重 N 时 a_n 在 n≤ceil(N/2) 的范围内非减，并且 a_n≤2a_{n−1}；其证明援引 Pouzet–Rosenberg。仅验证前半程增长不足以证明单峰，潜在再次上升只能在后半程寻找。原文还给反射型比较，精确量词应按原文核对。

## 为什么 McNamara–Steingrímsson 反例不解决 2.6

[itsdavis 的反例和证明](https://itsdavis.com/solved-conjectures/results/mcnamara-steingrimsson-rank-unimodality/proof/) 及 [形式化范围说明](https://itsdavis.com/solved-conjectures/results/mcnamara-steingrimsson-rank-unimodality/formalization/) 明确针对**任意排列区间** [σ,τ]，即 McNamara–Steingrímsson Conjecture 9.4 / Vatter Conjecture 2.2；其构造使用带前置最大元的 layered permutations 的大量直和，两个端点不是空排列与一个 layered 宿主的主下集。其相邻秩的严格下降再上升因此只否定较强的全区间命题，不能反向推出更弱的主下集命题 2.1，更不能推出仅 layered 主下集的 2.6。该页面声称提供 Lean 完整复核；其本身指出外部同行评议另论。不要把这当作 2.6 已解。

## 可复用的精确计数法

1. **贪心首次嵌入自动机**：从宿主当前位置 p 出发，对候选下一部件 j 跳到最左侧 ≥j 的宿主位置；无此位置则终止。每个能嵌入的 composition 有唯一贪心路径，因而每个字词计一次。以状态后缀为变量、j 为权重 j 建立有限动态规划，多项式初值 1。状态之间严格右移，计算精确整数系数；另用小实例直接枚举不同字词交叉检验。itsdavis [形式化页面](https://itsdavis.com/solved-conjectures/results/mcnamara-steingrimsson-rank-unimodality/formalization/) 链接了对 1/2 部件计数的 greedy subword 与加权递推证明，但其用于计算特定区间，不能因此宣称任意二进制理想单峰已证。
2. 若新添加的部件 t 是当前最大部件，[2611.28619v2, (2.1)](https://arxiv.org/html/2611.28619v2#S2) 给 F_{Xt}=1+S_t F_X，S_t=z+...+z^t。它是有条件的附加最大元公式；不能对任意追加部件使用。
3. 若 M 严格大于两侧所有部件，令 A=F_X、B=F_Y，则同文 (2.2) 的峰分解为 F_{XMY}=A+B+(S_M−1)AB；证明利用最长可装入左臂的前缀，避免重复计嵌入。对于多峰结构，直接把多个峰表达式相乘会重复或遗漏，须证明重叠处理。
4. 若只关心精确给定权重，可以使用贪心 DP 的整数系数，直接核验存在 i<j<k 且 a_i>a_j<a_k；保留完整宿主、完整秩向量和独立实现。枚举越出 weight 34 并非结构定理，单靠新的有限纪录不能解决主问题。

## 可能值得研究的边界

建议优先检查交替 1/2 宿主及其块长度变化、再检查最少 7 部件且多下降非 bitonic 的宿主；这两者只作为寻找结构机制的测试族，不是已知反例。一个可推广的二进制定理必须覆盖任意多交替块且克服后半程再次增长。与此同时，先搜索更近期公开论文、预印本和形式化结果，再声称任何新颖性。
