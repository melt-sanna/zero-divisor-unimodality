# 二部平面图诱导森林：有限查重记录

核查日：2026-12-03。仅文献筛查，没有声称新证明或排除所有未索引预印本。

## 重大重合：每面插立方体不是新构造

Felsner、Li、Trotter, [Adjacency posets of planar graphs](https://page.math.tu-berlin.de/~felsner/Paper/adjacency.pdf)，第 5 节第 7 页，Discrete Mathematics 310 (2010), 1097–1104，DOI [10.1016/j.disc.2009.11.005](https://doi.org/10.1016/j.disc.2009.11.005)：将二部平面图补为四边剖分之后，在每个面添四点，使这四点和原面四顶点诱导一个立方体，从而得到 3-连通四边剖分。文中还通过同文第 8.4 推论使用顶点—面关联图（径向图）。这直接否定“每面插立方体操作本身新颖”，但其目的为邻接偏序维数；未见其计算该操作下诱导森林的精确数值或声称本题相关的特定局部等式，不能反向推断后者已知。

## 猜想、取整与原始出处

原始书目：Jin Akiyama、Mamoru Watanabe, [Maximum induced forests of planar graphs](https://doi.org/10.1007/BF01788541), Graphs and Combinatorics 3 (1987), 201–202。[出版方页面](https://link.springer.com/article/10.1007/BF01788541)未提供可读正文，故无法核实 1987 原文命题编号、确切原话、取整与连通性，不可把后续文献编号当原编号。

[Wang–Xie–Yu, 2017](https://intlpress.com/site/pub/files/_fulltext/journals/joc/2017/0008/0001/JOC-2017-0008-0001-a005.pdf) Conjecture 1.1 为他们的复述编号：简单二部平面图 G 有 a(G) ≥ 5|G|/8；因 a(G) 为整数，等价于 a(G) ≥ ceil(5n/8)，并未要求连通。反例需 a(G) < ceil(5n/8)。论文第 1 节说 Q3 紧且两个 Q3 的四边形面之间加匹配可得更多紧例；连接构造已有先例。其定理是 a(G) ≥ ceil((4n+3)/7)。

注意一份 [Akiyama 传记文章](https://www.matem.unam.mx/~urrutia/online_papers/Akiyama-Article.pdf) PDF 文本提取把该猜想显示为 floor(5n/8)，并另要求 n≥4；同文另一转载 [识别成 ceil](https://www.academia.edu/143051543/Jin_Akiyama_A_Friend_and_His_Mathematics)，存在扫描/OCR 或作者表述差异，且原始 1987 文未取得。不要把这一处转写作为精确原文证据；现以 Wang 等明确实数不等式为研究目标，并注明原作精确用语待核实。

## 已知化简和例子

[Wang–Xie–Yu Lemma 2.3](https://intlpress.com/site/pub/files/_fulltext/journals/joc/2017/0008/0001/JOC-2017-0008-0001-a005.pdf) 在他们证明较弱下界时，已把选定最小反例化为连通四边剖分，并使用删点和同面顶点识别等局部归约（Notation 2.4–2.6 及后续多节）。这不是 5n/8 猜想的现成证明；取整和目标下界改变时不能直接移植每个局部引理。连通性方面，实数比例的不等式若对连通分量分别成立则相加成立，所以有反例便有连通反例；这是直接推论，不是对 1987 原文范围的断言。

[Dross–Montassier–Pinlou](https://doi.org/10.1016/j.dam.2016.06.011) Conjecture 4 复述 5n/8，指出不相交立方体为紧例，并引用 Alon 等结论：任意三角形自由图 a(G) ≥ n−m/4，特别是三次三角形自由图达到 5n/8。因而仅搜索三次二部图无法得到反例。[Shi–Xu](https://archive.ymsc.tsinghua.edu.cn/pacm_download/138/9019-Shi_et_al-2017-Journal_of_Graph_Theory.pdf) 对 m < floor(13n/8) 的特定稀疏范围已有结果，须核对使用该结果的全部条件。

## 2026 抢先及误判排除

[Heejae Jung Zenodo 21883880](https://zenodo.org/records/21883880)，2026-08-11，及其 [arXiv 版本](https://arxiv.org/html/2608.17350)：标题和正文均针对一般平面图 Albertson–Berman 半数猜想；构件为极大平面图，非二部图；引言把二部 5n/8 留作相关基准。该资料不构成本题反例。

[Cames van Batenburg–Goedgebeur–Jooken](https://arxiv.org/html/2608.23260) 第 2 节指出最小一般平面反例有 29 个顶点，其中 G29 有 80 条边、森林数 14；二部简单平面图 29 顶点至多 54 条边，故该图明确非二部。House of Graphs [57246](https://houseofgraphs.org/graphs/57246) 站点在当前静态读取仅返回需 JavaScript；论文指出相应小图按 Albertson-Berman 关键词检索。其 [Lean 项目](https://lean.up.railway.app/) 的 AB1 也明确是 29 点一般平面半数猜想，并非独立解决二部 5/8。

[Open Problem Garden 页面](https://www.openproblemgarden.org/op/large_induced_forest_in_a_planar_graph) 在两个猜想后紧邻列出 2026 反例，易误读为针对二部猜想；应以具体论文和图为准。按作者名、5n/8、bipartite planar、counterexample、cube face、radial graph 搜索，暂未发现直接解决该二部猜想的 2026 论文、未发现对每面插立方体的精确森林数公式；只是有限检索结果，不保证首创或开放状态。

## 点不交立方体打包的追加查重（2026-12-03）

待查具体命题：二部平面图两色类 B,W 中存在 t 个点不交 Q3 时，a(G)≥max(|B|,|W|)+t；存在额外异色顶点时的 +1，及 Q3 铺满时精确等式。关键词 cube factor、cube packing、vertex-disjoint Q3、forest number 和 feedback vertex set 的定向搜索中，未找到上述一般形式；这是有限查重，不构成新颖性保证，也不验证命题本身。

**最接近且需显式引用：** [Hung Le, A better bound on the largest induced forests in triangle-free planar graphs](https://arxiv.org/html/1611.04546), Lemma 2.1：平面图中诱导 Q3 的外连边数至多 3 时，删除该 Q3 后任意诱导森林都能扩张 5 个点。引言还定义 p(G) 为外连边数至多 1 的点不交 Q3 的最大数，并在主定理和证明中处理打包和额外连接；Observation 2.3 证明任意两个外连边至多 2 的 Q3 点不交。因此立方体森林扩张、立方体点不交打包和受限外连的精确 +5 都已有明确先例；这不直接证明任意外连数下 max(|B|,|W|)+t，必须逐项比较假设和结论。

逐面插入方面，[Felsner–Li–Trotter 2010 第 5 节](https://page.math.tu-berlin.de/~felsner/Paper/adjacency.pdf) 每面四个**新**顶点互不相同，但该面的立方体还包括四个**原边界**顶点。相邻的原四边形面共享一条边，因而对应立方体至少共享该边的两个原顶点；边界完全重合时可能共享四个。因此逐面产生的整块立方体一般不是点不交打包，不能据此直接适用打包命题或称得到 Q3 factor。面数、嵌入与其原始 3 连通化流程也须单独核对。

Q3 铺满情况的 5n/8 上界直接来自每块立方体的诱导森林至多 5 点，即使块间还有边也成立；文献中 [Dross–Montassier–Pinlou](https://www.lirmm.fr/~pinlou/pdf/dmp16d.pdf) 已用不相交 Q3 的并集给出精确等式，并不能据此推广到有任意块间连接的 Q3 factor。对剩余异色点的 +1，必须明确它是相对于所选择基准色类的另一类、且不在所有被选立方体内；未找到文献现成论断。

## 分数顶点树度猜想追加查重（2026-12-03）

[Bonamy–Kardoš–Kelly–Postle, Fractional vertex-arboricity of planar graphs](https://arxiv.org/html/2009.12189) arXiv:2009.12189v1（2020）Conjecture 1.2：**每个无三角形平面图**的分数顶点树度至多 8/5；二部平面图仅是其子类。作者不是 Aboulker。对非负顶点权重，等价于存在诱导森林取得总权重至少 5/8（线性规划对偶）；仅取全 1 权重得到 Akiyama–Watanabe 原始无权结论，反向不能直接推出权重结论。LP 对偶和分数覆盖作为一般理论已有先例，不能当新颖的立方体专属结论。

**重要后续：** [Naserasr, Pham, Pujol, Zhou](https://arxiv.org/abs/2505.16808) 2025 预印本、[Journal of Graph Theory 2026](https://onlinelibrary.wiley.com/doi/10.1002/jgt.70047) 给出一般平面图的分数顶点树度大于 2 的反例，推翻原文 Conjecture 1.1；所述 34 点图的数值为 2+2/25。它针对一般平面图，并未由此证明 Conjecture 1.2 的无三角形/二部版本失败。原作者的 2020 arXiv 页面仍列原版本；本轮未找到 Conjecture 1.2 或其二部特例的直接反例、全解或正式勘误，不能排除未索引工作。

原文 §1.1 明言：顶点传递图在 |V|/a(G) 与分数顶点树度间取等，且 cube 是其紧例；因此 Q3 分数顶点树度为 8/5 已有现成结论。原文 §2.1 Proposition 2.5 给一般局部分数扩张与接合相容性条件，Lemmas 2.6–2.7 给局部分数归约；搜索未见其对任意 Q3-factor 或多块立方体之间做逐边界状态 LP 求解，不能据此声称尚无人做过。

[Yu–Zuo, Fractional Vertex Arboricity of Graphs](https://cfc.nankai.edu.cn/_upload/article/files/c6/e1/a2c52bf04b1896f59003b5993582/f489750c-aa8e-40df-88fb-e4fc0a11747f.pdf) 亦在早期引入分数顶点树度并讨论 prism（Theorem 2 对一般 prism 给界，并非声称所有 prism 的精确值）。

关于 Hung Le：其 cube 论文本是 [2016 预印本、2018 发表](https://arxiv.org/abs/1611.04546)，不是 2010 论文。Lemma 2.1 是外连边 ≤3 时任意森林可扩张 5 点；Lemma 3.12 在立方体外连边 ≤5 且每个立方体顶点总度 ≤4 时给出相同 +5 延拓。文章 Claim 3.7 的论证处理外连边恰为 2 的立方体组成的循环情况，收集每块 5 点；这是严格受限情形，不是任意 Q3-factor 上的结论。该文 Theorem 1.2 的 LP 涉及 discharging 所需的系数约束和稀疏特殊子图数量，不应误说它已经给出本项目具体边界状态 LP。
