# 题源和查重记录

检索日为 2026-11-30。候选表中的编号沿用原论文。只有 7.1 有独立猜想编号，其余是作者在第 7 节编号列出的公开问题或猜测。

|候选|原始断言（用定义 2.6 的规定窗口计数）|筛选依据|
|---|---|---|
|第 4 项，猜想 7.1|当 2m≤K，前缀 1,3,…,2m−1、后缀 2,4,…,2m 的模式达到最大覆盖数。|排除。已有公开反例 K=8、m=4、j=2，竞争模式计数 9，指定模式计数 8。|
|第 6 项，双阶乘部分|对每个 m>2、每个 K>2m 存在一个 K-模式，对所有 j≥1 的覆盖计数都是 (2j−1)!!。作者要求统一代表。|排除。Nagy 已解决同一完整命题（详见下文）。原文命题 5.25 能给出起始的小模式，但其公式直接应用时因子是 binom(i(K−m)+ℓ,ℓ)，不能通过任意增加 K,m 保持步长 2。|
|第 8 项，五项截断|对任意两组模式及重叠量，前五个覆盖计数相同是否足以推出全部相同？|排除。Davis 给出随 L 变化的两个同长度模式，在前 L 项相同而第 L+1 项不同。取 L=5 即否定问题的第一个分支。|
|第 11 项，模十规律|14325 的重叠量为 2 时，覆盖数在 j+1 是二次幂时模 10 余 1，其余余 6。|排除。已有公开的实际排列计数模 10 及模 4 证明和形式化说明。|

题源为 N. Blitvić、M. S. Kammoun、E. Steingrímsson，*Permutations, Pattern Covers, Posets and Positivity: Part I: Patterns and Posets*，arXiv:2610.29846v1，2026-10-21。定义 2.2 给出序同构，定义 2.6 规定窗口，注 2.7 允许额外出现，第 3 节解释重叠相容性与保持计数的对称，第 5 节用偏序线性扩张计数，第 7 节提出上述候选。[版本记录](https://arxiv.org/abs/2610.29846) · [第 7 节原文](https://arxiv.org/html/2610.29846v1#S7)

第 4、11 项已有结果见 Omega Institute 的文献页，其中给出了原问题、定理范围、正式源码入口与反例的具体数字。第 8 项的另一个分支询问依赖模式长度的截断，Davis 的反例族允许长度随 L 变化。[Omega Institute 的逐项说明](https://the-omega-institute.github.io/trureturing-mdbook/Library/PermutationPatterns/blitvickammounsteingrimsson2026patterns.html) · [Davis 的反例族、证明和验证器](https://itsdavis.com/solved-conjectures/results/blitvic-kammoun-steingrimsson-packing-cutoff/)

## 第 6 项的最近结果

- Part I 命题 5.25、推论 5.27 包括长度三、重叠一的 132 双阶乘基例。第 3 节的坐标重排保留长度和重叠量。第 6 项要求在每个指定的新长度、新重叠量实现同一序列。我们的构造将旧的高标签偏序与一条强制位于其下的链拼接。偏序翻译和基例的计数都是已有工具，待查新的部分是覆盖全部参数的排列构造。[Part I](https://arxiv.org/html/2610.29846v1)
- Part II 研究相关序列的矩性质及特殊模式，包括 14325。对全文检索 “double factorial” 和 “ordinal” 未命中，此项检索无法排除其他措辞下的等价结论。[Part II 版本记录](https://arxiv.org/abs/2611.12829) · [Part II 正文](https://arxiv.org/html/2611.12829v1)
- Dwyer 与 Elizalde 研究连续模式的若干 Wilf 等价，比较各种规定出现位置的精细计数。单独给出等价判据，还需构造任意新长度 K、重叠 m 的代表并证明满足条件。Lee 与 Sah 研究的是 non-overlapping 模式（不同出现最多重叠一位）。[Dwyer–Elizalde](https://arxiv.org/abs/1801.08262) · [Lee–Sah](https://www.mit.edu/~asah/papers/1807.04921.pdf)
- 定向检索 the-omega-institute/trureturing 的 GitHub issue 与 PR。检索词 2610.29846 得四项，涉及第 4、10、11 项。联合检索 “double factorial” 与 “packing”、以及 “Wilf” 与 “packing” 均得两项，未找到第 6 项的统一代表。这只覆盖该库的 issue/PR 索引。[可重复的仓库查询](https://github.com/the-omega-institute/trureturing/issues?q=2610.29846)

对 “uniform double-factorial construction for consecutive-pattern packings” 和链与梳形偏序的定向复检定位到 Zoltán Nagy 的论文。其标题、参数、允许额外出现的条件和计数与第 6 项一致。该文已覆盖完整目标。早期核查漏掉了独立论文，必须排除。作者另报告配套 Lean 形式化，此处用于判断优先权的是公开数学主张和构造，未独立重跑该文的代码。[Nagy 原始论文及版本页](https://arxiv.org/abs/2611.06937)

## 第五个候选

Allie、Du Preez、Hefty、Mafunda，*Proximity and Remoteness in Trees with given Segment Sequence*，猜想 4.4。固定正整数段长多重集 D，猜测使最大平均距离最小的树有一个或两个分支顶点。第 4.2 定理及推论只处理除一个外各段等长的情形。Levinstein 的反例预印本给出三分支顶点的树，其最大平均距离严格小于同段长的全部一、二分支顶点树。两组例子均直接针对同一命题，按查重条件排除。本项目未独立跑该作者的验证器。[猜想与定义](https://arxiv.org/html/2611.27685v1) · [反例预印本](https://zenodo.org/records/24519729) · [作者代码](https://github.com/s66lem/conjectures/tree/main/results/allie-dupreez-hefty-mafunda-remoteness)

## 第二批候选和主攻题

|候选及编号|准确断言或位置|查重与选择|
|---|---|---|
|Kowitz–Zhao，猜想 26|对 $a_n=\sum_{k=0}^n\binom nk C_{n-k}F_k$，$n\ge1$ 的序列对数平衡。|排除。formal-conjectures #8580 公布了针对同一原始二项和的完整 Lean 证明声称与验证记录。|
|Koutschan–Krattenthaler–Schlosser，猜想 17|由定理 16 的行列式恒等式 (8.10) 定义的因子 $\mathrm{Pol}_n(x)$ 对所有正整数 $n$ 满足紧随该式列出的三阶多项式系数递推及三个初值。|备选。已知针对小指标的计算；登记缺少全指标余子式证书。|
|一般位置多项式，原问题 5.1，后文重述为 Problem 1|若 $\psi(G)$ 单峰，是否 $\psi(G\circ K_1)$ 也单峰？|排除。有针对完全二部图 $K_{36,51}$ 的反例报告。|
|Rather，猜想 1|每个模 $n$ 环的非零零因子图的独立多项式单峰。|主攻。原文定义与完整量词见 RESULT.md。|

Kowitz–Zhao 的文章发表于 2026-11-09，其期刊页面还提供作者的 LaTeX 源文件。2026-11-28 的仓库记录具体指向同一 A277220 序列。KKS 的备选题必须从行列式因子出发单独证明递推，按递推定义序列会漏掉这一要求。一般位置多项式的反例与零因子图的独立集计数分属不同问题。[Kowitz–Zhao](https://cs.uwaterloo.ca/journals/JIS/VOL29/Kowitz/kowitz7.html) · [A277220 公开记录](https://github.com/google-deepmind/formal-conjectures/issues/8580) · [KKS 原文第 8 节](https://arxiv.org/html/2401.08481#S8) · [猜想 17 计算记录](https://github.com/the-omega-institute/trureturing/issues/20468) · [一般位置冠图问题](https://arxiv.org/html/2603.06930) · [Wang 的反例预印本](https://www.researchgate.net/publication/405463285_Complete_Bipartite_Counterexamples_and_the_Rational-Slope_Phase_Diagram_for_Corona-Unimodality_of_General_Position_Polynomials)

### Rather 猜想的已有范围

1. Rather 在 2026-06-03 的预印本中讨论 $p,p^2,p^3,pq,p^2q$ 等形状，其中部分断言要求 $p<q$。第 3 节末的猜想 1 量化所有 $n$，第 4 节的三个不同素因子情形另列一个问题。文中用相同邻域的类及其大小分析独立多项式，因此分组的思想来自已有研究。[原论文与版本历史](https://arxiv.org/abs/2606.04789) · [定义和各节定理](https://arxiv.org/html/2606.04789v1)
2. Omega Institute 针对 $p<q<r$ 的子问题给出整个系数列的单峰性与对数凹性，并报告 Lean 证明。它限制素因子个数和指数。其另一个公开条目登记了任意 $n$ 的全称猜想和小范围核查。[三素数子问题](https://www.trureturing.org/research/rather-2026-zero-divisor-problem-one/) · [一般猜想的登记](https://github.com/the-omega-institute/trureturing/issues/30442)
3. MathDB 对同一全称猜想另设条目。登记中没有完整解答只反映该站的收录情况。已知关于部分模数独立数的公式只给出多项式最高次数，不能决定所有相邻系数的增减。[MathDB 的同题记录](https://mathdb.com/p/375092/unimodality-conjecture-for-independence-polynomials-of-zero) · [AbdAlJawad–Al-Ezeh 的独立数论文](https://www.m-hikari.com/imf-password2008/9-12-2008/alezehIMF9-12-2008.pdf)
4. 查新的等价措辞包括 “independence polynomial of the zero-divisor graph of the integers modulo n”, “eventual/asymptotic unimodality”, “finite exceptions”, “bounded neighborhood diversity”, “few-facet complexes” 和 “shifted binomial mixtures”。检索了 arXiv、论文索引、MathDB 与公开证明仓库；在本次获取的版本和检索结果中没有定位到勘误撤回此猜想，也没有定位到对任意充分大模数统一证明单峰性的文献。对 RESULT.md 的有限归约，**在已查范围内未发现先例**。这些检索无法排除尚未索引的结果。

2026-11-30 额外查询原预印本的正向引文。OpenAlex 在作品 W7163564523 报告 cited_by_count 为 0，按该作品过滤后返回 0 项。Semantic Scholar 对论文 56d1d6d7f0394912df1190d9667615db50afa435 的正向引文列表为空。上列三素数结果从作者的公开证明库直接找到，可见单靠引文索引会漏项。[OpenAlex 作品](https://api.openalex.org/works/https://doi.org/10.48550/arXiv.2606.04789) · [OpenAlex 正向引文](https://api.openalex.org/works?filter=cites%3AW7163564523) · [Semantic Scholar 正向引文](https://api.semanticscholar.org/graph/v1/paper/56d1d6d7f0394912df1190d9667615db50afa435/citations)

在有限证书全部通过后，复查原文的定义、猜想 1、定理 3.2 及第 4 节 Problem 1。再次检索 “Rather Conjecture 1 zero divisor unimodality all n”, “arbitrary modulus”, “finite reduction”, “independence polynomial bounded neighbourhood diversity”。最近的同图全系数定理要求三个两两不同的素数；例如 $n=16$ 则不在其假设内。另一篇同作者的文献研究独立支配集（每一个未选顶点都须有已选邻居），在某些模数上给出非单峰性；其系数与本题不同。对这里覆盖一切整数模数的单峰性断言，**在已查范围内未发现先例**。[原文猜想](https://arxiv.org/html/2606.04789v1#S3) · [三素数证明及范围](https://www.trureturing.org/research/rather-2026-zero-divisor-problem-one/) · [独立支配多项式的原论文](https://doi.org/10.1016/j.tcs.2025.115594)

原文第 3 节的编号条目逐字写作 “The independence polynomial of zero divisor graph of ring $\mathbb Z_n$ is unimodal.” 紧接着的开放式追问才转向任意环。编号条目未另写 $n$ 的下限。正文证明所有 $n\ge2$，另在允许零环的约定下形式化处理了 $n=1$ 的空图。[猜想原文及上下文](https://arxiv.org/html/2606.04789v1#S3)

### 一般图定理与原题的假设比较

Chudnovsky 与 Seymour 的定理 1.1 对无爪图证明独立多项式实根，进而可以从实根和非负系数推出单峰。模 30 时，取中心 15 和叶子 2、4、8。中心乘三个叶子分别为 30、60、120，叶子两两乘积为 8、16、32。这四个非零零因子恰好诱导一只爪，故无爪假设不能覆盖此族。模 15 时，零因子图为 $K_{2,4}$，两侧分别是大小 2、4 的极大独立集。因此，要求所有极大独立集等大的定理同样不能覆盖此族。[Chudnovsky–Seymour，定理 1.1](https://www.columbia.edu/~mc2775/roots.pdf) · [Rather，图的定义及两素数情形](https://arxiv.org/html/2606.04789v1#S2)

逐条查看一般猜想的公开登记及其评论。登记的题面针对全部模数，评论中的独立计算核对到 $n=32$。三素数结果另有定理、证明和专门的源码入口。两者须按实际证明的范围区分。对同一原图、任意模数、全部系数的弱单峰结论，**在已查范围内未发现先例**。[一般猜想及评论](https://github.com/the-omega-institute/trureturing/issues/30442) · [三素数结果](https://www.trureturing.org/research/rather-2026-zero-divisor-problem-one/)

阈值图的相关结论也有额外假设。Levit 与 Mandrescu 证明反正则图的独立多项式对数凹，并给出一个独立多项式为 $(1+x)^6+10x$ 的阈值图，系数依次为 $1,16,15,20,15,6,1$。所以即使知道某个零因子图是阈值图，仍需利用其他性质才能推出单峰。模 15 的图还含有诱导四圈，已经超出阈值图类。[Levit–Mandrescu 原论文，第 3、8 页](https://arxiv.org/pdf/1007.0880)

