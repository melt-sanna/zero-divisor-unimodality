# 多项式乘积单峰性：文献适配核查

核查：2026-12-03。令 a≥2，f_a(x)=1+2x+x²+⋯+x^a。问题是任意有限乘积 ∏f_{a_i} 的系数是否单峰。**更正：两个任意因子的全参数单峰性已有 Brown 2019 定理；此前遗漏了该直接结果。三个及以上因子的整个族是否已有文献覆盖仍在追查，不能声称开放或成立。** 当 a=1 若按“均匀段+x”定义应为 1+2x；记号重叠时须明确约定。下文统一 a≥2。别把该纯多项式问题直接等同于 Vatter 猜想；两者之间还须另证具体约化。

## 已可直接套用的特例

Keilson–Gerber 型结论：无内部零的非负对数凹序列与非负单峰序列卷积仍单峰；[公开原文中定理的陈述](https://www.carpathian.cunbm.utcluj.ro/wp-content/uploads/2007-vol-23/carpathian_2007_23_108_116.pdf)，Theorem 2.4，及 [Vatter 命题 2.3](https://arxiv.org/html/2602.16355v3#S2)。f_2=(1+x)^2 对数凹，每个 f_a 单峰。因此任意个 f_2 再乘一个任意 f_a 的情形成立。Brown 2019 另已证明两个任意因子的结果，见下节；三个及以上 a≥3 的因子不能仅据此一般卷积定理归纳：f_a 在下标 2 的对数凹条件为 1²≥2·1，错误。连续均匀因子 1+⋯+x^a 的乘积确实对数凹，但这里每个因子额外增加 x，不能省略这个扰动。

## 偏序集：normal 不等于所需的 log-concave 或 Peck

每个 f_a 可实现为有限分级偏序集的秩多项式：秩 0 一点，秩 1 两点，秩 2 到 a 各一点；两秩 1 点都夹在秩 0 点和秩 2 点之间，之后接链。其直积的秩多项式正是所求乘积。此实现是 normal / normalized matching：非平凡的相邻层仅为 1→2、2→1 的完全连接，其余是 1→1。但当 a≥3 时秩列 (1,2,1,1,...) 不对数凹，也不秩对称，因此不是 Peck（a=2 为例外）。

[Madiman–Wang–Woo, Proposition 3.1](https://par.nsf.gov/servlets/purl/10093903) 明确要求两个 normal 因子具有对数凹的（加权）Whitney 数，才保证乘积具有该结论；[Engel, Theorem 4.6.2](https://ndl.ethernet.edu.et/bitstream/123456789/33751/1/102.pdf.pdf#page=91) 同样有此假设。因子虽 normal，却不满足对数凹假设，故不能直接应用；normal 本身或 Sperner 性质也不能直接给出乘积秩单峰。[Proctor–Saks–Sturtevant 乘积结果的陈述](https://par.nsf.gov/servlets/purl/10093903#page=9) 要求每个因子 Peck，秩不对称已排除此直接应用。若采用只在 rank 1 添加孤立叶子的另一偏序结构，其 normal 性也会因叶子无上邻而失败；秩多项式相同不意味着两种偏序同构。

## 概率解释与假设缺口

f_a/(a+2) 是一个质量函数：在 {0,...,a} 每点分配 1/(a+2)，另在 1 处增加 1/(a+2)。所求乘积按常数归一即这些相互独立变量和的分布。标准离散均匀分布对数凹，但添加该尖峰后，对 a≥3 不再对数凹；[单峰与强单峰的定理](https://arxiv.org/html/2602.16355v3#S2) 不可逐因子直接套用。[Lefèvre–Utev 2013](https://www.numdam.org/item/10.1051/ps/2012012.pdf) 关于对称单峰密度的卷积亦不直接适用：这里是离散分布且 f_a 在 a≥3 时不对称。一般单峰分布相加并不必保持单峰。

[Aly–Bouzar 2003, Proposition 3.1](https://www.ism.ac.jp/editsec/aism/pdf/055_3_0523.pdf#page=9) 对广义离散 α-单峰提出卷积结论，但其输出是改变了 α 参数的广义单峰，不能直接等同普通秩单峰；需要验证各因子和目标 α 的具体假设，未发现现成的推论覆盖全族。[普通多项式系数的均匀分布卷积文献](https://arxiv.org/abs/0708.2341) 研究不含本题单点尖峰的分布，不能直接引用为本问题证明。

## 与 composition 理想的邻近结果

[Chen, SSRN 7385218](https://papers.ssrn.com/sol3/Delivery.cfm/7385218.pdf?abstractid=7385218&mirid=1) 摘要报告两个单调 composition 宿主的秩多项式之积具有 tail log-concavity；[Zhang–Zhang 2611.28619v2](https://arxiv.org/html/2611.28619v2) 涉及单下降或 bitonic 宿主的单峰性。不能仅因形式上出现乘积便认定适用：f_a 的 x 系数为 2，而任意非空 composition 的不同权重 1 广义子词只有 (1) 一个，故 f_a 不是该文定义下的单个 composition 秩多项式。即使找到其他相等改写，也须逐项核实宿主满足定理假设。

## 检索结论的边界

检索了精确系数、带尖峰的离散均匀分布、normal/Peck 产品、两份组合文献；目前没有发现“任意个任意 a_i”完整结论。进一步查重宜搜索不同符号及旧期刊全文，特别是非对称单峰序列的卷积类和 normal 非秩对称偏序集产品；任何新证明仍须核对既有结果。本文仅对文献和定理假设作比较，没有提出或验证一般证明。


## 补充：双叶 rooted forest 的严格对应与文献边界

按本轮提出的精确对应，设 P_a 为两个互不可比的极小元，上方叠加长度 a−2 的链（a≥2）。理想要么在两个极小元中任取子集，要么已包含二者并取上方链的非空初段，故

    R_{J(P_a)}(x)=(1+x)^2 + x^3+...+x^a = 1+2x+x²+...+x^a.

这里 a=2 时上链为空。对不交并 P=⊔P_{a_i}，每个理想唯一分解为各分量理想，故 R_{J(P)}=∏f_{a_i}。对于 a≥3，每分量是恰有两个极小叶的 rooted tree（取最大端为根）；a=2 是两个孤点，并非单个有根树，但仍是森林。一个分量对应的 J(P_a) 是有限分配格；多个分量对应这些格的直积。

Brown 2019 已覆盖含两个此类分量的全参数乘积；三个及以上分量仍在追查，不能据此断言新颖。应严格区分：

- [Bóna–Gómez Aiza, arXiv:2610.03579v2](https://arxiv.org/abs/2610.03579) 研究若干 rooted tree 家族中理想大小的**平均值**及渐近，非对每个固定森林的秩序列单峰定理；不能直接推本问题。
- [Oğuz–Ravichandran 的 fence 单峰定理的后续文献说明](https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/plms.70204) 适用于单个 fence/ribbon poset 的理想格。a≥4 的 P_a 在两叶汇合点有 Hasse 图次数 3，故不是 Hasse 图为路径的单个 fence；不交并亦不能自动当一个 fence。每分量单峰也不自动保证任意乘积单峰。
- 它们确为 series-parallel / N-free 的特例，但不能仅凭这些类名推出理想秩单峰。直接反例：取 P=A_2⊕A_3，为二元反链在下、三元反链在上的序和，是 series-parallel 且 N-free；理想多项式为 (1+2x)+x²(1+x)^3=1+2x+x²+3x³+3x⁴+x⁵，有 2>1<3 的谷。P 的 Hasse 图是 K_{2,3}，不属于本题 rooted forest；这只排除“所有 series-parallel/N-free 均单峰”的直接套用，不排除更强的树形定理。
- [Grady–Poznanović arXiv:1908.11760](https://arxiv.org/abs/1908.11760) 证明的是树的**标号下降统计**单峰，非 J(P) 按理想大小的秩多项式。类似 [rooted tree 的 plucking polynomial](https://arxiv.org/abs/1601.03465) 和森林 independence polynomial 都须检验统计量：独立集按顶点数计时一次项系数等于顶点数，而 f_a 的一次项为 2、次数 a≥3，故 f_a 本身不可能是普通简单图的独立集多项式。允许移项、替代变量或更复杂双射的证明仍需另证。
- 文献中的 order polynomial Ω(P;t) 计数 P 到 t 元链的保序映射；本题 R_{J(P)}(x) 按理想的**大小**计数。两者并不相同，见 [order polynomial 的定义与 J(P) 关系](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/plms.70204)。广义 order-polytope 的 Ehrhart、h*、tree-descent 结果亦不得未经明确变换直接调用。


## 更正：Brown 2019 已证明两因子全参数

[Tricia Muldoon Brown, Journal of Integer Sequences 22 (2019), Article 19.2.8, Theorem 2(iii)](https://cs.uwaterloo.ca/journals/JIS/VOL22/Brown/brown4.pdf) 给两个 broom 的根合并的秩单峰判别，其中 m=n=2 时，无论把手长度 p,q≥0 如何均单峰。把其秩多项式按总次数反序，分别得到 f_a 和 f_b，其中 a=p+2、b=q+2；反序和卷积交换，且保留单峰性，故 f_a f_b 的全参数单峰性是已有结果。此前仅给“一个任意因子乘若干 f_2”的结论，遗漏了强得多的两因子定理；今纠正。该定理本身只给两个 broom 的结果，不能直接将其迭代为三个以上。

### 对三因子及以上的定向追查

按 Brown 论文完整标题、作者、"merged brooms"、rooted subtree、binomial-convolution 和多个 broom 等关键词检索；检查了 [期刊原始页面及修订史](https://cs.uwaterloo.ca/journals/JIS/VOL22/Brown/brown4.html)、[作者 arXiv 版本](https://arxiv.org/abs/1810.08235) 和 [作者公开列出的 OEIS A320657](https://oeis.org/A320657)。现找到的公开记录均落在两个序列/两个 broom，未发现三个或任意多个 m_i=2 broom 的单峰定理或反例；这一搜索未穷尽所有引用，不能声称该问题公开未解。尝试查询 OpenAlex 引用索引时网络连接被重置，故本次**未完成系统的引用图追踪**。后续应使用可用的引文数据库，以 Brown 2019 与 arXiv:1810.08235 两个版本分别查引用，再核查每篇实际命题。

Brown Definition 1 的 m=2 因子（去掉无限尾零并从零起幂）是 g_p(x)=1+x+...+x^{p-1}+x^p(1+x)^2，其中 p=0 时第一项为空。其次数 p+2，逐项反序 x^{p+2}g_p(x^{-1})=1+2x+x²+...+x^{p+2}=f_{p+2}(x)。因此两个参数 p,q 的对应完全精确；这不是仅仅“相似”或依赖树形图直观。对于任意多个因子，同样的反序与乘法恒等式把问题等价改写为多个 m_i=2 broom 根合并的 rooted-subtree 秩单峰，但 Brown 的 Theorem 2 所证仅有两因子。一般 m_i 的合并并非总单峰：其文中已给两个 broom 的反例；故不能简单引用“根合并保持单峰”。
