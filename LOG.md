# 研究日志

**最终状态（2026-11-30）**　Rather 猜想 1 的全称定理及峰位表述已由 Lean 4.33.1 编译通过。下文按研究顺序保留各次断点，末节记录最后的重放、失败样本的处理和公理审计。[最终证明](RESULT.md) · [原始编译记录](proof-evidence/final-replay.log)

## 2026-11-30 · 第一批候选

1. 原工作区是空 Git 仓库。之前的埃及分数有限范围验证没有提供本题所需的完整结论，因此重新从文献选题。
2. 在 Blitvić、Kammoun、Steingrímsson 的 Part I 第 7 节比较第 4、6、8、11 项。第 4、8、11 项都找到针对原断言的已公开结果。第 6 项先查原文第 3、5 节、Part II、固定出现位置的 Wilf 等价及 Omega 仓库条目，随后尝试统一构造。
3. 以 132 的双阶乘高标签偏序为起点，在相邻窗口之间传递一个严格降序的低标签链。参数 K=7,m=3 给出模式 5437621。一般情况下第一个高标签压住所有低标签，故只需计数梳形偏序的线性扩张。单纯套用原文命题 5.25 时步长随 K−m 变化，没有得到这一统一构造。
4. 对逐行条件、低高分离、高标签计数、物理位置重标号进行了 Lean 4.19.0 检查。子结论已归档。最终复检用 “uniform double-factorial” 和 “chain comb” 命中了 Zoltán Nagy 的同题论文；其参数范围及结论都一致。按查重门槛立即终止整合。归档的七个源码全部可编译，尚未写成关于原始全部位置排列的总定理。这个分支作为复现保存。[Nagy 的论文](https://arxiv.org/abs/2611.06937)
5. 切换至树的固定段长猜想 4.4。原文已有一条特别长的段、其余等长时的结果。查到 Levinstein 的反例预印本及代码后排除，未在此开展枚举。[反例](https://zenodo.org/records/24519729)

## 下一轮

继续从别的原论文取题。优先检索命题的数学内容、等价表述和单独发表的预印本；只查原章节编号或单一形式化项目容易漏掉同题工作。评分和目标状态仍待新的、完整通过两项核查的结果。

## Rather 猜想 1

- 初始观察：相同加法阶的顶点在外部有相同邻居。设加法阶为 $s,t$，边条件变为 $st\mid n$，同组大小 $\varphi(s)$。选了两个互不关联的实现交叉检查：加法阶压缩递推与原始顶点的独立子集生成。
- 执行 `python verify_zero_divisors.py --last 1500 --direct 30`。首末界、输出与算法证据见 RESULT.md。小例中未发现严格下降后的回升。将重点从增加上限转向系数不等式。
- 排除的推理：把独立多项式写成若干单峰多项式之和，无法单靠各项单峰推出总和单峰。最大独立集中的顶点通常与外部相邻，也不能据此直接提取全局的 $(1+x)^\alpha$ 因子。
- 可行路线：每个正项为 $x^j(1+x)^l$，其中 $j\le\tau(n)$。利用所有加法阶大于 $\sqrt n$ 的组获得独立集。在中心区间估计二阶差分，在中心之前和之后分别控制一阶差分。已逐类核对素数、素数平方、不同两素数以及计重素因子至少三个的情形。
- 进一步用边数 $2E\le n\tau(n)$ 控制小层增长，并用显式除数界给出统一的有限归约。RESULT.md 的纸笔证明覆盖 $n\ge2^{96}$。该界与精确计算区间之间仍有巨大空隙。
- Lean 4.19.0 的项目源码直接定义原图、独立集和“先降后升”的判据，内核核对 $2\le n\le12$。这一小范围结果与整个猜想的 Lean 验收之间仍有距离。
- 继续点：把按所有类选择得到的粗界换成按极大已占用约数类（反链）分组。在有限范围内，可把算术保守界不通过的模数按素因子形状再分，使用精确的独立多项式做最后核查。需要先估算真正无法被判据覆盖的模数数量。

## 有限区间的独立集平滑证书

设顶点分成独立集 $U$ 和其余 $B$ 个顶点，$L=|U|$。若每个外部顶点在 $U$ 中至少有 $3B+2$ 个邻点，则独立多项式在 $\lfloor L/2\rfloor$ 处有峰。证明按外部所选独立集 $S$ 分组。空集给出 $(1+x)^L$。对非空 $S$ 令 $s=|S|$、$d=|N(S)\cap U|$、$r=L-d$，该组给出 $x^s(1+x)^r$，且 $d\ge3B+2$。

记 $D_t(k)=\binom tk-\binom t{k-1}$，越界项取零。当 $1\le k\le\lfloor L/2\rfloor$ 时，Vandermonde 恒等式给出 $D_L(k)=\sum_i\binom di D_r(k-i)$。任何负项在 $i'=2k-r-1-i$ 处有相反的正值，满足 $i<i'\le d-i-1$，故成对贡献非负。若 $D_r(k-s)<0$，对应配对的净贡献至少为 $[\binom d{s+1}-\binom ds][-D_r(k-s)]\ge\binom ds[-D_r(k-s)]$。全部外部组此步的损失与 $D_L(k)$ 的比值至多为 $\sum_{s=1}^B\binom Bs/\binom{3B+2}s\le\sum_{s=1}^{B}3^{-s}<1$。故总系数增长至 $\lfloor L/2\rfloor$。当 $2k\ge L+1$ 时，因 $r+2s\le L$，每个移位二项式从 $k-1$ 到 $k$ 的增量均非正，空集项亦然。

对 $\Omega(n)=2h+1$、$h\ge1$，取最大公因数 $g$ 满足 $1\le\Omega(g)\le h$ 的所有顶点作为 $U$。任意两类的最大公因数乘积所含的素因子（计重数）少于 $\Omega(n)$，从而产品不能被 $n$ 整除。对每个外部真约数 $1<g<n$，互补类 $n/g$ 全部在 $U$，大小为 $\varphi(g)$，并且与该外部类完全相邻。故 $\min_{g\text{ 外部}}\varphi(g)\ge3B+2$ 足以认证。

另一个可选独立集对所有模数适用。对真非平凡约数 $g$，定义 $F(g)=\varphi(n/g)/\varphi(g)$，取 $F(g)>1$ 的所有类，以及 $F(g)=1$ 且 $g<\sqrt n$ 的类。Euler 函数在整除序上单调，所以 $F$ 在整除序上单调不增，并且 $F(n/g)=1/F(g)$。若 $n\mid gj$，则 $n/g\mid j$，因而 $F(j)\le1/F(g)$；两个选中类不可能相邻，在平局情形 $gj<n$。同一论证也排除了所选类的内部边。此处整类选取，平方根类留在外部。对上述两种 $U$ 都可逐约数精确计算一个外部顶点在 $U$ 的度，即 $\sum_{j\text{ 在 }U,\ (n/g)\mid j}\varphi(n/j)$。该精确度满足下界时应用同一平滑证书。

在 $2\le n<2^{34}$ 内，先按公开特殊族、CRT 大素因子和 CUTOFF.md 的阈值筛选，对剩余模数依次测试三个条件。[residuals.cpp](residuals.cpp) 的奇数重数互补类证书移除 15,398 个；对相同 $U$ 精确计度新增 0 个；对 $F$ 选取的 $U$ 精确计度再移除 41,359 个。最终 1,085,155 个模数留待核查，最小为 16，最大为 183,783,600。序列（按程序枚举次序输出十进制，每行一个 LF）长 8,443,261 字节，SHA-256 为 `a6fcd2433c9c9183ae9b5b776e2aa317914b8b46c15574311d6474ef002c1358`。全范围输出无重复；截至 $10^6$ 的 264,429 个结果逐项与独立的逐整数试除遍历吻合。剩余名单不构成反例清单。

## 全范围重放和形式化断点

1. 旧筛的第一轮对 1,085,155 项留下 37 项符号未定和 56 项资源回退。保留主项时，用互补约数类不能同选这一事实估计 $(1+x)$ 基底的加权绝对系数和，错误上界向外增大一个二进制定点单位。该判据消除了全部 93 项。用同一个可执行文件从头重跑全部旧余项，每项均通过。
2. 再取消对 $p^3,p^2q,pqr$ 已有定理的依赖，只使用 $\Omega(n)\le2$ 的初等证明。生成了 1,716,343 个不同的余项，包含旧表并新增 631,188 项。四个进程的重跑和从头生成输入的串行重跑都通过；输入和逐行输出的 SHA-256 完全一致。以 $n=2,\ldots,1201$ 的完整精确系数数组另行对照，共检查 266,369 个差分。实际输出、生成命令和独立复核方法见 [RESULT.md](RESULT.md)。
3. 核对了原命题采用互异顶点、允许平方为零的非零顶点，$0$ 不参与，且峰前后允许平坡。Lean 中已经有实际原图的正项展开、组容量的可达性、二项式中心质量、约数计数界以及由 $n\ge 2^{34},\Omega(n)\ge3$ 构造原图大独立集的证明。尚需把全部图不等式、有限筛和区间证书同最终 Lean 命题连接。原 C++ 运行及散列不能替代这一步。

**无穷段的 Lean 检查。** 完成原图中心曲率、上尾不增、三个区间的接合，以及全部至多含两个素因子的模数。随后编译 `RatherCutoff.lean`，定理 `ZeroDivisors.large_modulus_unimodal` 直接量化每个 $n\ge 2^{34}$ 并推出原图 `Unimodal (coefficients n)`。对该定理执行 `#print axioms` 实际输出为 `[propext, Classical.choice, Quot.sound]`。形式化证明中的短项估计取权重 $2^{-\sum\lfloor e_i/2\rfloor}$，每个块的几何权重之和至多 4，从而少用一次实数幂估计。完整全称命题的未完成部分已缩小为有限侧的 Lean 重放与完备性。


### Lean 对截断算术及平滑证书的复核

使用 Lean 4.33.1 和 mathlib 编译了三个模块。[CutoffArithmetic.lean](CutoffArithmetic.lean) 的 `scalar_cutoff` 用真实约数个数及二进制分段归纳验证了 $n\ge2^{34}$ 情形的两个标量界。[CutoffWitness.lean](CutoffWitness.lean) 的 `prime_independent_witness` 在原图中构造了大小至少 $n/(2p)$ 的独立集；`minFac_cube_of_three_factors` 将至少三个计重素因子的条件连接到 $p^3\le n$。

[Smoothing.lean](Smoothing.lean) 的 `graph_decomposition` 按独立集与外部顶点集的交集建立双射，并得到精确的二项式分组。`covers_deficit` 用带符号的 Vandermonde 恒等式证明单组下降量的界；`mixture_step` 汇总所有组。`zero_divisor_peak` 最终作用于字面定义的零因子图独立多项式系数：对给定不交分解 $U\cup W$，若 $U$ 独立且每个外部顶点在 $U$ 内至少有 $3|W|+2$ 个邻点，则系数从秩零到 $\lfloor|U|/2\rfloor$ 单调不减，此后单调不增。这条定理使用分解及度下界作为输入；每个具体模数的输入证书仍须另外提供。

[SmoothingArithmetic.lean](SmoothingArithmetic.lean) 进一步编译通过了两个返回 `Unimodal (coefficients n)` 的算术接口。`large_prime_unimodal` 覆盖 $n=mP$、$m\ge2$、$P$ 为素数且 $P\ge3m$；证明直接在余数代表中计数非零倍数。`outside_degree_eq` 证明外部顶点在选定最大公因数类并集中的度精确等于相邻各类的 Euler 函数之和。`class_certificate_unimodal` 据此只需检查选中类的独立性和逐个外部类的整数不等式。

### 困难模数 4,925,220 的完整内核复核

[PairUpper.lean](PairUpper.lean) 按 $\min(s,n/s)$ 对加法阶分组，求各组可贡献块大小的最大值之和。选择 $s$ 后，同组另一个互补阶不能进入该分支。`pairTailTerms_exact` 证明基于这个上界提前结束递归仍能准确保留截断以上的全部有符号系数。

[HardTail4925220.lean](HardTail4925220.lean) 的 `verified` 直接证明 `Unimodal (coefficients 4925220)`。全部 94 个真阶及其权重均与素因子分解核对。具体图有 3,712,931 个顶点，度数和为 217,354,560。独立集见证使 $\alpha\ge3,704,500$，初始度数判据覆盖到秩 15,722，接续的增长定理覆盖到 1,852,073。尾部以 3,702,500 为截断点，保留其上 12 个非零项；利用几何比值误差界和互补对剪枝，Lean 内核直接检查尾部证书。该例没有使用第 4 节加权质量估计。Lean 4.33.1 编译退出码为 0。
### 三个大模数的加权尾部验收

[HardTail.lean](HardTail.lean) 给出通用因子表证书检查器 `hardTailCheck`，并证明返回真可推出原图的 `Unimodal (coefficients n)`。[HardTail4925220.lean](HardTail4925220.lean) 的 `generic_pass` 将原有的 12 项证书送入该入口，`verified_by_generic` 给出内核检查过的具体结论。

[HardTilt.lean](HardTilt.lean) 的 `hardTiltCheck_sound` 把加权截断误差、初段增长和尾部区间符号接回原图。[DirectTilt.lean](DirectTilt.lean) 用完整真阶表中每对互补阶的两项闭式求积，`directTiltBound_eq` 证明它等于逐纤维计算的原上界。自补阶只计一次。

Lean 4.33.1 执行 `lean --run HardTiltSamples.lean` 时，固定截断宽度 105，自动计算起点、中心和升降区间。三个模数各保留两个非零项。下表记录同一进程内包含参数生成和完整布尔验收的时间，排除一次性模块导入。

| 模数 | 截断点 | 尾部起点 | 中间秩 | 布尔值 | 用时 |
|---:|---:|---:|---:|:---:|---:|
| 58,198,140 | 48,063,399 | 24,031,097 | 24,031,752 | true | 0.731 秒 |
| 116,396,280 | 96,166,487 | 48,082,446 | 48,083,296 | true | 1.305 秒 |
| 183,783,600 | 150,136,951 | 75,067,483 | 75,068,528 | true | 2.227 秒 |

三行数值是解释执行的结果。通用可靠性定理和 4,925,220 的具体证书均已由 Lean 内核检查。

### small-pass 全表的 Lean 原生验收

[SmallPassRuntime.lean](SmallPassRuntime.lean) 读取归档的六位掩码，并遍历 117,628 页。置位槽从页号和页内偏移重建模数，取得因子分解提议，将其送入 `IndexedReplay.withFactors` 核对乘积、素性和次序，再执行 `cachedAutomatic n F false`。该掩码 SHA-256 为 `2650d4777ec2e2fe6c3338ca07f9ea5ed7f31806f5fccbeee396347b0d17407f`，1,716,343 个槽共有 1,050,630 项置位。

[SmallPassCertificate.lean](SmallPassCertificate.lean) 的 `all_pages_pass` 已通过 Lean 4.33.1 的 `native_decide`。由此得到 `small_bit_sound`，对每个有效页及页内偏移，置位即推出原图系数单峰。全表归约耗时 159.3 秒，另用了 296.2 秒从源代码重建 34 个项目模块并链接插件，复用了相同工具链生成的 2,990 个第三方包对象。再次从共享缓存导入最终模块后，`#print axioms` 列出 `propext`、`Classical.choice`、`Quot.sound` 和本次封闭等式的 `SmallPassCertificate.all_pages_pass._native.native_decide.ax_1_1`。最后一项明确记录对 Lean 原生编译器的信任。

Windows 上可按 [replay_residual_native.py](replay_residual_native.py) 中的命令复现。传入相同工具链的已编译包对象缓存可缩短构建时间；缺少对象时脚本从包的 Lean 生成 C 源文件编译。

## 全称定理的最终检验

1. Lean 的有限覆盖检查遍历因子形状、各形状允许的素数以及相应的整数判据。`conjecture_of_index` 给出的数学归约只剩一个前提，即索引中每个模数的原图结论。把独立 C++ 输出重新按模 2048 的商余数编码，`python pack_residual_index.py` 输出 `1716343 distinct moduli; 117628 pages`。逐项重算归档散列并核查每行符号区间，最小保留模数为 8，最大为 240,901,123。[覆盖定理](FiniteCoverageCertificate.lean) · [复核脚本](pack_residual_index.py)
2. 快速路径通过 1,050,630 个槽，剩 665,713 个。开发过程中，困难路径还在 49 个小模数上返回未判定，最小为 360，最大为 1680。保留原图假设，改取有符号二项式的完整整数计算，并覆盖 $2\le n\le2048$ 整段共 2,047 个模数。对 $n>2048$ 的剩余槽，再用带截断误差的整数区间证书。两个分支以同一页、同一槽、同一模数为指标接回原图。[小模数校验](IntegerResidual.lean) · [分支合并](IndexAssembly.lean)
3. 困难表在单独目录从源码重建 41 个项目模块和运行插件，使用与锁定 Lean 版本相同的 2,990 个第三方包对象。构建用时 298.5 秒。随后 Lean 原生重放用时 1,471.3 秒，输出 `Certificate checked in 1471.3s.`。快速表的独立构建与重放分别为 296.2 和 159.3 秒。[困难表实录](proof-evidence/hard-replay.log) · [快速表实录](proof-evidence/small-replay.log)
4. 以重新生成的困难表优先，再导入快速表及其余已检查模块，用 `replay_proof.py --mode final` 重新编译 `RatherConjecture.lean`，退出码为 0，再次导入并打印公理。`rather_conjecture` 和 `rather_conjecture_mode` 均列出相同七项，包含四个 `native_decide` 封闭计算和三个标准 Lean 公理。原始输出的 SHA-256 是 `96f067d24d63a405430fcfb8b2ba663a0e50c74cda90eb3f76f082f4340f4ab4`。完整交付采用实际执行过的分阶段构建和终端复查；源码重放入口同时支持从空输出目录开始。[编译记录](proof-evidence/final-replay.log) · [公理输出](proof-evidence/axioms.txt) · [实际输入散列](proof-evidence/provenance.json)
5. 回到作者的编号原文，逐项核对排除零、允许自乘为零的顶点、边要求两端互异、计算全部独立集、允许相邻系数相等、峰不超过独立数和次数外的零尾。再查同一作者的另一种多项式、三素数定理和一般图定理，保留了拒绝套用它们的具体小图。对全模数结论，**在已查范围内未发现先例**。[原始定义](ZeroDivisors.lean) · [查重记录](SOURCES.md)
