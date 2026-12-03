# ABS Conjecture 58：电路分拆文献查重（2026-12-01）

## 结论和范围

目前没有找到对“所有三顶点有向 Euler 多重图的电路分拆多项式实根”的直接先例，也没有找到用户提及的四顶点非实根例的已发表出处；**未找到不等于新结果**，也不意味着该三顶点命题成立或四顶点例正确。本次仅查文献，未验证任何具体图、计算或证明。猜想 58 同时覆盖无向与有向 weakly Eulerian 图，三顶点有向结论即使成立也只是窄子类。

## 原始命题、计数约定

[Arratia–Bollobás–Sorkin, The Interlace Polynomial of a Graph](https://arxiv.org/abs/math/0209045), Journal of Combinatorial Theory B 92 (2004), DOI 10.1016/j.jctb.2004.03.003, arXiv HTML Conjecture 58：任意 weakly Eulerian graph or digraph 的 k-circuit partition 数随 k 单峰。其 Conjecture 57 第二部分是全部简单图 G 的 xq_G(1+x) 单峰；仅当 G 是 Euler 回路给出的 circle graph 时由 Theorem 24 与对应 2-in/2-out 有向图的电路分拆相连，二者不可混同。电路指可重复顶点但边不重复的闭迹，区别于只按简单圈分拆或只计互异边集合而忘记顶点连接方式；平行边视为不同弧。

## 真实被引检索

2026-12-01 使用 DOI 查询 [OpenAlex 作品 W1976190799](https://openalex.org/W1976190799)，返回 cited_by_count=113；取得被引列表请求遭 429 限速，因此这不是 OpenAlex 完整引文遍历。使用 Semantic Scholar DOI 引文接口成功取得第一批最多 100 条（未保证完整或覆盖所有预印本），其中 2026 [Chen–Jin–Ma 不可约性](https://arxiv.org/abs/2608.07847)、2022 [Eubanks-Turner 等 lollipop/tadpole](https://www.ejgta.org/index.php/ejgta/article/download/1175/pdf_214)、2010 Danielsen–Parker、2009 [Anderson 等森林](https://www.math.unl.edu/~aradcliffe1/Papers/Interlace.pdf) 都是实际被引方向；查到的是原文被引而非对 Conjecture 58 的直接解答。对上述具体论文的快速标题/摘要核查未找到三顶点有向多重图全体实根定理或四点非实根例。Semantic Scholar 的排序和索引不保证全部数学文献；尚未逐一全文阅读所有引用，也未获取 MathSciNet、zbMATH 完整引用链。

## α-permanent、线图、Young 陪集

[Vere-Jones 1988](https://doi.org/10.1016/0024-3795(88)90053-5) 已引入 α-permanent 和行列式幂相关展开；[Mertens–Moore 2013](https://dokk.org/library/theoryofcomputing_v009a006) 明确指出有向图边作顶点所得 line graph 中，每个 circuit partition 对应一个置换，并用其 fermionant 表示 j(G;−k)。这说明 α-permanent/置换循环数表示早有先例，不能宣称是新表达式。

有关 α-determinant 的 [group–subgroup/Young 型文献](https://doi.org/10.1016/j.jcta.2015.02.002) 和 [陪集矩阵系数讨论](https://u-ryukyu.repo.nii.ac.jp/record/2012658/files/vol34p005.pdf) 已研究置换群与循环数；本次未核到其定理恰好等于给定入出弧分块的 Young 陪集循环数多项式，也未找到该陪集的三顶点实根或四顶点非实根分类。不得从相近代数形式推断已证或未证。

## 2026 Alon–Tarsi 手稿的准确内容

Nils Juenemann [The Alon–Tarsi conjecture at orders 26, 94 and 118, Hexagon 2611.01286v1](https://hexagonmath.org/pdf/2611.01286v1)，2026-11-29，是 Hexagon 编号而非同号 arXiv；为未独立审证的近期研究稿。§2 定义一般有向 Euler 图的 transition system 与 j(G;t)，但其主要对象是完全无圈双向图 K_n* 及带圈版本。Lemma 2.1 对一个圈给出 j(G;t)=(t+d−1)j(G−ℓ;t)，d 是删圈前入度；Lemma 2.2 对 K_n* 的任意弧子集 F 给出 [x^F]det(I−X)^a=j(F;−a)，并说明 α-permanent/MacMahon 母式来源；Lemma 2.3 对 j(K_n*;t) 证明 t(t+1)…(t+n−2) 整除。它有 K₃* 的一个 transition-system 示意图，但**没有因此证明所有三顶点有向 Euler 多重图实根**；全文搜索 unimod 无命中，未见猜想 58 的证明或四顶点非实根实例。稿件关于 Latin squares 的广泛主张未在本次核验，不能当作已接受定理。

## Martin／Tutte 与有向无向的不同归一化

[Mertens–Moore](https://dokk.org/library/theoryofcomputing_v009a006) 公式 (5)：平面图 G 的定向 medial 图 G_m 满足 j(G_m;z)=z^{c(G)} T_G(z+1,z+1)，其中 c(G) 是连通分量数。故应处理平移和 z 的幂；T_G(x,x) 的原系数序列并非电路分拆序列。更一般的有向及无向版本分别是 j(D;x)=x m(D;x+1)、J(H;x)=x M(H;x+2)，见 [Ellis-Monaghan–Merino 综述](https://arxiv.org/abs/0806.4699)，需按其版本核对多分量约定。不同文献可能称多项式 Martin 并采用不同平移。

[Ellis-Monaghan–Moffatt 2022](https://dare.uva.nl/id/ca83b8c4-54f4-4f8a-8669-b461abc88aed) 综述 medial、Martin、Kauffman bracket 及 transition polynomial，表示联系广泛而成熟，但不自动推得共同的单峰性。

## 检索边界

本轮检索 `circuit partition polynomial three vertices real rooted Eulerian`, `four vertices nonreal roots`, `alpha permanent Young subgroup cycle polynomial`, `Martin Tutte medial`, `2611.01286`；加两套引文数据库的实际请求。未对所有被引文章全文检索；未核查扫描版、非英语资料、未索引的个人网页或不可公开访问数据库，也未用给定三顶点公式/四顶点具体系数反向搜索（本任务未提供该公式或示例）。因此优先权与开放性仍不确定，发表前须提供精确式子和例子后再做指纹检索。

## 追加：三顶点闭式、割点与四点例的指纹检索

以 `stage-50/RESULT.md` 中的有向三顶点参数 a,b,c,h、三项阶乘权重和 rising-factorial 公式为对象，检索 `Eulerian digraph circuit partition polynomial three vertices`, `three vertices alpha permanent hypergeometric`, `circuit partition polynomial real-rooted vertex` 等；未找到可确认与该一般公式或其全体实根结论相同的已发表定理。搜索主要依赖可检索标题和摘要，参数名称及表述可能完全不同；不可断言原创。Vere-Jones 的一般行列式幂、Hexagon 2611.01286 的对应系数公式都已存在，不能称行列式母式本身新颖。

**割点确有直接早期先例。** Martin 的旧有 2-in/2-out 有向情形在 [McKeown 博士论文 §3.5，Definition 3.5.2](https://era.ed.ac.uk/server/api/core/bitstreams/5c1dad4d-ffee-4554-9d39-10c52f648b1a/content#page=64) 已用割点乘积递推定义：割点拆出两部分时 m′(Γ;τ)=τ m′(Γ₁;τ)m′(Γ₂;τ)。[Brijder 综述 Theorem 2.5](https://rbrijder.win.tue.nl/chap_interlace_tutte_martin.pdf#page=4) 也给出 2-in/2-out 的割点规约。要严格对照 Martin 变量、自由环与当前 j_D 归一化；这些明确覆盖度为 2 的情况，但本次未找到完全相同的任意 d₁,d₂ 上升阶乘商公式。即使一般式暂无命中，也应把低度割点法标注为既有，且不能据搜索未命中断言一般式新颖。

**反馈顶点集 2。** 搜索 `circuit partition feedback vertex set polynomial` 及对应 Eulerian、Martin 等关键词，未找到针对其大小为 2 的电路分拆全体实根或单峰定理。需区分“有向反馈顶点集”删点后无有向圈与“底层简单图反馈顶点集”；二者不是同一条件，且三顶点结论不自动覆盖两者中任一种的任意大图。该查询没有穷尽同义词、旧文献或隐含表述。

**四顶点非实根障碍是原作者结果的立即实例。** ABS 原文 Conjecture 57 后指出 q(K₁,₃)=2x+x²+x³；同文 Theorem 24 将 circle graph H 对应的有向 2-in/2-out 图电路多项式写为 xq_H(x+1)。因此词 01230321 若确有 K₁,₃ 交错图，其给出的 j(x)=x(x+1)(x²+3x+4) 的非实根是已发表公式的直接代入；具体词构造也许方便展示，但不应称独立发现或新反例。该多项式系数仍单峰，不能否定 Conjecture 58。参见 [ABS 原文](https://arxiv.org/abs/math/0209045) 与 [星图通式汇总](https://janos.cs.technion.ac.il/COURSES/236603-11/gp-catalogue-nov2010.pdf#page=18)。

**近期原猜想解答。** 定向检索 `circuit partition unimodality Eulerian conjecture 2026`、MathDB 及此前被引结果，未发现 58 的完整解答；[MathDB 条目](https://mathdb.com/p/377583/circuit-partition-unimodality-conjecture-for-weakly-eulerian) 显示未刷新，不能视为权威状态核查。依然未完成全部引用论文的全文审查或专业数据库追溯；只能报告有限检索未命中。审稿或公开之前还须按完整公式、不同记号及有向/无向版本再次核验。

## 追加：有向高次数到 2-in/2-out 的混合网络查重

**现成的重要先例：半概率交换网络逼近均匀置换。** Czumaj, [Random Permutations using Switching Networks](https://www.dcs.warwick.ac.uk/~czumaj/PUBLICATIONS/CONFERENCES/Czumaj-STOC-2015-703-712.pdf), STOC 2015，研究固定、分层、无适应性的随机交换网络及接近均匀分布。Groenland–Johnston–Radcliffe–Scott, [Perfect shuffling with fewer lazy transpositions](https://arxiv.org/abs/2208.06629), Theorem 5 明确转述：任意固定 c，有长度 O(n log n) 的独立 lazy transpositions，每次交换概率均为 1/2，其乘积分布与 S_n 均匀分布的总变差为 O(n^{-c})。因此**随机半概率交换网络逼近均匀置换不是新颖工具**。需注意其渐近误差陈述以 n 为变量；若论证固定 d 且误差任意小，须另行调用固定有限群随机游走收敛或重复网络的严格论证，不可直接把固定 c 的渐近界当作任意精度。

**精确与近似的区别：** 同一篇的主要定理构造有限 lazy transposition 序列使 S_n 分布精确均匀，但一般交换概率 p 可变化。它没有证明纯粹每次 p=1/2 的无权二路节点能有限步精确均匀；对 d≥3，有限个公平二元选择共有 2^N 个等权状态，而 d! 有奇因子，简单等权网络的所有 d! 路径数不可能相等。这只排除这个特定等权置换网络的精确均匀，不排除其他非均权、额外元件或多项式层面的间接精确部件。

**电路多项式归约的既有范围：** ABS [原文](https://arxiv.org/abs/math/0209045) 证明 2-in/2-out 及 circle interlace 图的电路分拆联系，并将一般 Euler 图的 circuit partition 定义为更广对象；Ellis-Monaghan–Merino [综述](https://arxiv.org/abs/0806.4699) §3.4 给出一般 Euler 图的状态和多项式及不同次的 Martin 表述；Garijo 等 [Homomorphisms and Polynomial Invariants of Graphs](https://iti.mff.cuni.cz/series/2007/354.pdf) 说明适当加权可把 4-regular transition polynomial 理论拓展到任意偶度有向 Euler 图。这些已核范围**不是**已核实的、由无权二路交换网络实现一般有向电路分拆系数逐项逼近的归约，也没有找到该方法证明一般有向 Conjecture 58 等价于 2-in/2-out 版本的原文。

**Aigner–van der Holst 与相关查询：** 本轮定向搜索 `circuit partition polynomial 2-in 2-out reduction Eulerian`, `Martin polynomial degree 4-regular gadget`, `transition polynomial degree reduction`, `Eulerian digraph circuit partition mixing transpositions` 等，以及已检索综述和原论文；未找到明确的同一有向单峰性等价定理或更强精确 gadget。仅搜索到 Aigner–van der Holst 的 interlace/Martin 文献线索，未完成其全文及其所有后续引文的逐项查核；不能将未命中当作原创性证明。

论证范围需要独立检查：逼近应针对**固定原图的每个有限系数**且保持归一化；如果用严格谷值传递，须证明极限系数有相应严格差距以及足够大的有限网络保持两侧不等式。局部 2-in/2-out 网络是否引入额外封闭电路、连接后是否保留连通性及 circle graph 条件也须逐项处理。即使有向等价成立，ABS 58 的无向 Euler 图半边匹配部分仍不能因此自动解决；把该结论称作“全体 58 等价”会超出范围。
