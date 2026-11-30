# 零因子图独立多项式的单峰性

**Rather 的猜想 1 成立。** 对每个 $n\ge2$，模 $n$ 环的非零零因子图中，按大小计数的独立集个数先不降、后不升。Lean 4.33.1 已检查原图上的全称定理与峰位定理。证明对 $n\ge2^{34}$ 给出统一不等式。较小的模数经筛选后余 1,716,343 个，全部由精确整数运算覆盖。有限部分的四项封闭计算使用 Lean 的原生编译器。独立的 C++ 实现也已逐项复核。[最终定理](RatherConjecture.lean) · [公理审计原始输出](proof-evidence/axioms.txt)

## 题面和量词

Bilal Ahmad Rather 在 *Combinatorial and analytic aspects of independence polynomials of zero divisor graphs* 的猜想 1 中，提出对**每个**整数 $n\ge2$，图 $\Gamma(\mathbb Z/n\mathbb Z)$ 的独立多项式单峰。顶点取 $1\le a<n$ 且 $\gcd(a,n)>1$ 的剩余类。两个**不同**的顶点相邻当且仅当 $n\mid ab$。记 $i_k$ 为恰选 $k$ 个两两不相邻顶点的方法数，$i_0=1$，$\alpha$ 为最大独立集大小。结论要求存在 $0\le m\le\alpha$ 使 $i_0\le\cdots\le i_m\ge\cdots\ge i_\alpha$。原文还问到其他环，本项目选择的是编号猜想中关于 $\mathbb Z/n\mathbb Z$ 的断言。[原文第 3 节末](https://arxiv.org/html/2606.04789v1#S3)

## 无穷部分的定理与证明

**若 $n\ge2^{34}$，则 $\Gamma(\mathbb Z/n\mathbb Z)$ 的独立多项式单峰。** 下面给出有限判据及其证明要点，附录给出每一个不等式、取整边界和素数区间的整数核算。[完整证明与常数复算代码](CUTOFF.md)

记 $d=\tau(n)$、$B=\lceil\log_2 n\rceil$、$H=d+3B+12$。一个不依赖渐近记号的充分条件是
$$ H\ge50,\qquad\alpha\ge144H^2,\qquad\alpha\ge24\sqrt n. $$

1. **分组。** 用 $g=\gcd(a,n)$ 给顶点分组，大小为 $\varphi(n/g)$。两不同顶点相邻恰当 $n\mid gg'$。满足 $n\mid g^2$ 的所有顶点共同构成一个团，其大小小于等于 $\sqrt n$：这些顶点恰好是 $\prod_{p^e\parallel n}p^{\lceil e/2\rceil}$ 的非零倍数。其余每组内部无边。指定是否选一个团顶点、是哪一个，再指定独立集恰好接触的无边组，得到互不相交的计数组。若接触的组大小为 $m_1,\ldots,m_r$，计数组的多项式是 $x^\epsilon\prod_v((1+x)^{m_v}-1)$，其中 $\epsilon\in\{0,1\}$。令 $T=\epsilon+\sum m_v$，所有兼容计数组都满足 $T\le\alpha$。
2. **中心之前。** 每个计数组中的独立 $k$ 集有恰好 $T-k$ 个组内扩展，每个 $(k+1)$ 集的前驱至多有 $k+1$ 个。于是 $T\ge2k+2$ 的组，下一系数相对本系数至少增加 $1/(k+1)$。其余各组在第 $k$ 层至多贡献 $2^{2k+1}$。第 $k$ 层有贡献的组数同时受 $(d+1)^k+\sqrt n(d+1)^{k-1}$ 和 $(1+\sqrt n)2^d$ 控制。固定一个最大独立集可得 $i_k\ge\binom{\alpha}{k}$。在 $2\le k\le 2H$ 用 $\binom{\alpha}{k}\ge(\alpha/k)^k$；在 $2H\le k\le\alpha/2-H$ 用 $\binom{\alpha}{k}\ge4^k(3/2)^{\min(k,\alpha-2k)}/(2k+1)$。附录第 1 节逐项核算，这两个下界均超过所有可能不增的组在第 $k$ 层总贡献的 $k+2$ 倍。故 $i_{k+1}>i_k$。$k=0,1$ 由 $i_1\ge1$ 和 $\binom{\alpha}{2}>n$ 处理。
3. **中心。** 利用 $(1+x)^m-1=x\sum_{e=0}^{m-1}(1+x)^{m-1-e}$，把每组展开为正项 $x^j(1+x)^\ell$，其中 $j\le d$。在 $|k-\alpha/2|\le H+2$ 内，令 $h=k-j$。长项 $\ell\ge\alpha-6H$ 的中心二阶差分除以本项系数 $\binom{\ell}{h}$ 等于
$$\frac{\ell+2-(\ell-2h)^2}{(h+1)(\ell-h+1)}\ge \frac1{5\alpha},$$
这里的二阶差分取 $2i_k-i_{k-1}-i_{k+1}$ 的方向。短项可按各 $e_v$ 求几何级数：同组有 $\ell\le\alpha-\sum e_v$，故 $2^\ell\le2^{\alpha-9H/2}2^{-\sum e_v/4}$。求和时每组付出至多 $7^d$，所有短项在任一层的质量合计不超过 $2^{\alpha-3B-10}$。另一方面，移动中心二项式系数至多 $H+3$ 个位置，给出 $i_k\ge 2^\alpha/(2(\alpha+1))$。前述短项界保证长项曲率完全压过短项可能的负贡献。因此连续一阶差分在中心严格递减。
4. **上尾。** 各项满足 $\ell+j\le\alpha$，故当 $2k\ge\alpha+d$ 时均从 $k$ 到 $k+1$ 不增。此区间与中心重叠，中心也与上升区间相接，所以差分一旦变负便无法再变正。
5. **验证算术条件。** 若 $n$ 有至少三个计重素因子、最小素因子为 $p$，则 $\alpha\ge n/(2p)$。若还有素因子 $q\ne p$，取所有被 $p$ 整除而不被 $q$ 整除的剩余类；若 $n$ 是素数幂，取 $p$ 进赋值恰好为 1 的剩余类。由 $p\le n^{1/3}$，当 $n\ge2^{34}>48^6$ 时可得 $\alpha\ge24\sqrt n$。按最小素因子分为六档，对小素数逐个计算 $(e+1)^5/p^e$ 的上界，再比较 $\sqrt\alpha$ 和 $12H$。六档的比值下界均在 $n\ge2^{34}$ 上递增，只需在 $2^{34}$ 核对。附录第 2 节附确切整数及自包含代码。计重素因子少于三个时只余空图、团或完全二部图；后二项式行之和的初项修正及峰值比较见附录第 3 节。

## 大素因子情形的补充判据

这一判据还可筛掉有限剩余区间的一部分。设顶点分成无边集 $U$（大小 $L$）与其他顶点 $W$（大小 $b$）。若 $W$ 每个顶点至少有 $3b+2$ 个邻居在 $U$ 中，则 $\lfloor L/2\rfloor$ 是一个峰。

固定非空独立集 $S\subseteq W$，令 $s=|S|$、$d=|N(S)\cap U|$、$r=L-d$，则其扩展贡献 $x^s(1+x)^r$，空集贡献 $(1+x)^L$。写 $D_t(k)=\binom tk-\binom t{k-1}$（越界按零）。在 $1\le k\le L/2$，用范德蒙德卷积展开 $D_L(k)=\sum_i\binom di D_r(k-i)$。若 $D_r(k-i)<0$，令 $i'=2k-r-1-i$，则 $D_r(k-i')=-D_r(k-i)$ 且 $i<i'\le d-1-i$，因此配对总贡献非负。特别在 $i=s$ 贡献负时，与其配对的权重至少为 $\binom d{s+1}$，所以
$$D_L(k)\ge\left(\binom d{s+1}-\binom ds\right)\max(0,-D_r(k-s))
\ge\binom ds\max(0,-D_r(k-s)).$$
这里 $d\ge3b+2\ge3s+2$。所有 $S$ 的可能负贡献相对 $D_L(k)>0$ 的比例至多 $\sum_{s=1}^b \binom bs/\binom{3b+2}s\le\sum_{s=1}^b 3^{-s}<1$。因此严格增加到 $\lfloor L/2\rfloor$。其后，因 $r+2s\le L-2$，所有非空 $S$ 的项都不增，基项也不增。

现在令 $n=mP$、$m\ge2$、$P$ 为素数且 $P\ge3m$。按中国剩余定理，取 $U$ 为模 $P$ 分量非零的非单位，这些顶点两两乘积非零。于是 $L=(P-1)(m-\varphi(m))$，$b=m-1$。其余每个顶点均邻接所有 $P-1$ 个模 $m$ 分量为零、模 $P$ 分量非零的顶点，且 $P-1\ge3b+2$。这就给出该族的精确峰位置。

## 从小例子核对图的定义

在项目根目录运行下列命令，只需 Python 标准库。主算法按加法阶分组，递推中分别排除、选取当前组。核对程序对原始模乘图直接生成独立集，用独立的计数方式逐系数比对。

~~~powershell
python verify_zero_divisors.py --last 1500 --direct 30
~~~

实际输出：

~~~text
n=2..1500; literal crosschecks=29
unimodality failures=[]
log-concavity failures=0; first ten=[]
~~~

另用 Lean 4.33.1 核对了原图定义。源码直接按非零零化子定义顶点，按模乘定义边，再枚举无重复的独立子集。其 `Conjecture` 写出原全称命题，`unimodal_two_through_twelve` 证明了 $2\le n\le12$。例如 $n=12$ 的非零系数为 $1,7,13,9,2$。在项目目录运行 `lean -DwarningAsError=true ZeroDivisors.lean`，本次实际结果为退出码 0，标准输出为空。源码只依赖 Lean 的 Std，使用内核 `decide`。[Lean 源码](ZeroDivisors.lean)

上述小例用于交叉检查原始顶点模型。全范围的有限证明如下。

## 有限部分的覆盖与复核

取 $2\le n<2^{34}$。计重素因子数 $\Omega(n)\le2$ 时直接应用附录第 3 节的证明。其余情形由 [residuals.cpp](residuals.cpp) 的 `--include-three` 模式枚举。这个模式也覆盖三个素因子的各次幂分拆，因此最终计算对 Rather 与 Omega 的特殊族结果没有依赖。

每个整数唯一写成 $p_1^{e_1}\cdots p_t^{e_t}$，其中素数严格递增且各 $e_i\ge1$。前十一个素数的乘积大于上限，所以 $t\le10$。若最大素因子 $P$ 的指数至少为二，则 $P\le\sqrt n$。若它的指数为一，写成 $n=mP$，则 $P\ge3m$ 的情形已由上节证明，余下 $P<\sqrt{3n}<227024$。所以同一张素数筛覆盖全部余项。程序先用最小的 $t$ 个素数确定可行的指数向量，再依次填入实际素数；每一层用当前素数及相继最小的素数计算完成该向量所需的最小乘积。该乘积超界时，所有更大的选择也超界。

给定最小素因子 $p$、指数向量和暂定上界 $V$，除数数目 $d=\prod(e_i+1)$ 固定，$H(V)$ 控制一切 $n\le V$ 的 $H(n)$。因 $\alpha\ge n/(2p)$，超过 $\max(8192,288pH(V)^2,2304p^2)$ 的 $n\le V$ 自动满足附录判据。故用它反复收紧 $V$ 合法。保留的叶子又检查一个显式独立集的大小，以及上节平滑引理中的外部度条件。两个可作为 $U$ 的具体构造、平方根自配类的处理见 [LOG.md](LOG.md)。留下的全部模数作为整数校验器的输入。

[verify_batch.cpp](verify_batch.cpp) 在基底 $(1+x)^\ell$ 上对独立多项式作删除递推。对不直接展开的低次数，附录第 4 节证明了统一余项界。程序将每个 $k$ 的归一化一阶差分包含于一个向外取整的区间，以整数算术同时处理连续的 $k$。允许峰处有一个符号未定的单步，其两侧分别已证不降、不升，因此该步的任一符号均可取峰。直到 $k=\alpha-1$ 的每一步均被覆盖。超过 $\alpha$ 的系数均为零。[差分、截断与整数误差证明](CUTOFF.md)

以支持 `__int128` 的 64 位 Clang 或 GCC 及 Python 3.11 或更高版本，在本目录运行下列命令。Windows 可将两个输出名和脚本参数改成带 `.exe` 的对应名称。

~~~sh
c++ -O3 -std=c++17 residuals.cpp -o residuals
c++ -O3 -std=c++17 verify_batch.cpp -o verify_batch
python replay_certificate.py ./residuals ./verify_batch
~~~

最终汇总的实际数据如下。两种不同的源输入遍历在 $10^6$ 以内还逐项核对了全部 316,330 个余项。全范围按固定顺序逐行比对。每个模数均只出现一次。

| 项目 | 结果 |
|---|---|
| 全部保留模数 | 1,716,343 |
| 通过 / 无法判定 / 回退 | 1,716,343 / 0 / 0 |
| 输入 SHA-256 | `bdf17851e97a1eb16a770687f6014b57650e023d9b73bd742b75aa27581518bd` |
| 规范化逐行输出 SHA-256 | `fecf1eda796b856b0d0a149c58da97102149afe6b7f9a30c223ee1d1047768b8` |

[有限证书包，含完整输入和带区间的原始输出](zero-divisor-finite-certificate.zip) · [从源码重跑、检查顺序与散列](replay_certificate.py)

## 形式化验收

Lean 已把原始顶点独立集逐项计数、按加法阶分组的多项式递推和正项分组展开连接起来。对任意 $n>0$ 和任意 $k$ 的桥接定理是 `ZeroDivisors.orderRec_coeff`。最大组的容量等于真实图的独立数，任意 $k$ 的系数至少为 $\binom{\alpha}{k}$。Lean 已通过原图上的完整无穷段定理 `ZeroDivisors.large_modulus_unimodal`，对每个 $n\ge2^{34}$ 均成立，也已通过全体 $\Omega(n)\le2$ 的原图结论。内核对这两个定理以及有限证书健全性 `Rather.FiniteVerifier.graphAccept_sound` 的实际公理审计均只列出 `propext, Classical.choice, Quot.sound`。[无穷段定理](RatherCutoff.lean) · [公理审计](Audit.lean)

书面推导取 $B=\lceil\log_2 n\rceil$ 和实平方根。Lean 的 `CutoffArithmetic.height` 使用 $\lfloor\log_2 n\rfloor+1$，在二的幂上多计一位。`RatherCutoff.sufficient` 使用自然数平方根。形式化证明分别验证这些整数约定下的充分条件，并得到相同的截断 $2^{34}$。[算术截断](CutoffArithmetic.lean) · [原图的截断定理](RatherCutoff.lean)

筛选枚举了 17,864,931 个候选叶子。对于 $n<2^{34}$，覆盖定理证明，每个需要进一步处理的模数都出现在索引中。索引共有 117,628 页。位掩码把 1,716,343 个模数分给两套检查器。对于使用给定因子表的模数，检查器核对乘积、素性与顺序，再验证原图上的系数判据。掩码只决定由谁计算。[枚举与覆盖](FiniteCoverageCertificate.lean) · [索引与检查器的衔接](IndexAssembly.lean)

第一套检查器通过了 1,050,630 个槽。其余槽在 $n>2048$ 时使用精确的整数上下界和互补约数的尾项估计。$2\le n\le2048$ 另由有符号展开一次验证全段。把这三条结论接入覆盖定理，得到 `ZeroDivisors.rather_conjecture`。`rather_conjecture_mode` 给出开头的峰位表述，并处理超过独立数的全零尾部。若把模数 1 也纳入，图为空，独立多项式为 1。`rather_conjecture_positive` 同时覆盖这一约定。[快速检查器](SmallPassCertificate.lean) · [困难余项检查器](HardPassCertificate.lean) · [小模数整段](SmallResidualRange.lean) · [峰位和零尾](Mode.lean) · [最终定理](RatherConjecture.lean)

### 从源码复现最终 Lean 定理

在 64 位 Windows 上准备 Git、Python 3.11 或更新版本，以及 Lean 工具链管理器 elan。在解压后的项目根目录运行以下命令，使用新的输出目录。脚本取得锁定提交的 mathlib 依赖，编译本项目的 Lean 源码与原生插件，重算全部有限声明，最后重新编译全称定理并打印其公理。首次运行需要网络及可容纳 mathlib 和编译产物的磁盘空间。工具链为 Lean 4.33.1，mathlib 提交为 `0df444a360eaa60ab8c11dca51a86af692955474`。[重放脚本](replay_proof.py) · [依赖锁](lake-manifest.json)

~~~powershell
python replay_proof.py --build .lake/replay-proof
~~~

若已准备好锁定版本的依赖，可用 `--lake-root PATH` 指向该项目。`--mode final --artifacts PATH` 从已生成的 Lean 模块重查最终命题。此次验收先分别计算各张表，随后以该模式重新编译最终命题，实际退出码为 0。两条最终定理的公理输出均包含下列七项，顺序相同。[原始终端审计](proof-evidence/axioms.txt)

~~~text
propext
Classical.choice
Quot.sound
FiniteCoverageCertificate.all_blocks_checked._native.native_decide.ax_1_1
HardPassCertificate.all_pages_pass._native.native_decide.ax_1_1
SmallPassCertificate.all_pages_pass._native.native_decide.ax_1_1
Rather.SmallResidualRange.acceptance._native.native_decide.ax_1_1
~~~

前三项是标准 Lean 公理。后四项分别对应有限筛的完整遍历、困难余项、快速余项和 $2$ 至 $2048$ 的封闭布尔计算，使用 `native_decide`，这部分的可信范围包含 Lean 原生编译器与执行环境。图计数、筛选完备性、各检查器的可靠性和无穷段均有 Lean 证明。C++ 的复核另附输入、逐行符号证书和散列。

## 查重结论

原论文处理若干素因子形状。最接近的公开全系数结果证明了 $n=pqr$、$p<q<r$ 时的单峰性与对数凹性。它的素因子限制不能推出这里的全模数单峰性。对本文结论，**在已查范围内未发现先例**。检索日期、后续引用、公开登记、等价措辞，以及不能直接适用的一般图定理均列在题源记录中。本结果尚未经同行评审。[查重记录](SOURCES.md) · [原论文](https://arxiv.org/html/2606.04789v1#S3) · [三素数结果](https://www.trureturing.org/research/rather-2026-zero-divisor-problem-one/)
