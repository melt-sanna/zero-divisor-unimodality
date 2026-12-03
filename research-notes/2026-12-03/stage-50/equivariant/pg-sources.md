# 投影几何 inverse Z 与 GL(q) 对角张量：一手文献图谱

核查：2026-12-02。核心：PG(r−1,q) 的候选系数公式在 Gao–Li–Xie 论文中已有，属于 q-niform 定理在 k=n=r 的特例；但强 **Kronecker** 不等式不是其强 **诱导** 定理，未检索到 PG 全参数对角张量版本的明文证明。

## 已有精确系数

[Gao–Li–Xie v1 Theorem 3.6，尤其式 (33)](https://arxiv.org/html/2601.17314v1#S3.SS3) 给 q-niform U_{k,n}(q) 的系数。令 k=n=r，式 (33) 化为 C_i=R_{GL_i×GL_{r−i}}^{GL_r}(St_i ⊠ St_{r−i})，其中 R 是从相应抛物子将 Levi 表示膨胀后诱导，St_0=1。原文在 i≤floor(r/2) 给式 (33)，另一半由同式中的镜像项给出，交换块的 Harish–Chandra 诱导同构。这里 n=k 的 q-niform 以超平面为地集；通过有限向量空间与对偶空间的配对，与点构成的 PG 作用相差对偶自同构拉回，因此公式适用但应明确作用约定。原文 Theorem 3.6 的式 (32) 同时给出每个系数的 unipotent 不可约分解。

同一 [Theorem 3.6 与 Proposition 3.7](https://arxiv.org/html/2601.17314v1#S3.SS3) 已覆盖所有 q-niform 截断的显式系数、等变单峰和强诱导对数凹。其诱导积进入 GL_{2n}，不能替代 Conjecture 1.4 在同一 GL_n 的逐点角色乘积。有限检索未见上述 PG 或截断 PG 的全参数强 Kronecker 不等式被明文解决；这不证明不存在后续工作。

## 对角张量与检验覆盖

[Letellier 2012](https://arxiv.org/abs/1204.2690) 研究 unipotent 输入张量积中 **unipotent 输出**的重数，证明它们为 q 的非负整系数多项式；对于两个输入之差须比较各自多项式，单独非负不证明差非负。非 unipotent 输出完全不能忽略。[Letellier–Rodriguez-Villegas 2024/2025](https://arxiv.org/abs/2401.09968) 明确指出 generic 与 unipotent 是不同情形，非 generic 不可直接 q→−q；[HLRV](https://arxiv.org/abs/0810.2076) 的 generic character-variety 结果须核实 generic 条件，不能未经证明直接视为本题所有不可约的公式。

新近 [Letellier–Rodriguez-Villegas 2026-11-23](https://arxiv.org/abs/2611.31602) 为 St^{⊗m} 中 unipotent 输出给组合公式；它对端点 Steinberg 相关筛查有价值，但 C_i 一般是抛物诱导，且输出不止 unipotent，故并非本题全不可约证明。以上原文提供的是 q 参数公式，未在本次核查中核实一个满足本题全部输出的 rank-stability 定理，不能将对称群稳定 Kronecker 公式直接迁移。

## q=2 可复用完整角色表

q=2 时 GL_n(2)=SL_n(2)=PSL_n(2)，所以 GAP Character Table Library 的以下命名就是所需群，包含全部复不可约，而非仅 unipotent 部分：

| n | GAP 名 | 共轭类/不可约数 | 一手表目录 |
|---|---|---:|---|
| 5 | L5(2) | 27 | [CTblLib L5(2)](https://www.math.rwth-aachen.de/~Thomas.Breuer/ctbllib/ctbltoc/data/L5%282%29.html) |
| 6 | L6(2) | 60 | [CTblLib L6(2)](https://www.math.rwth-aachen.de/~Thomas.Breuer/ctbllib/ctbltoc/data/L6%282%29.html) |
| 7 | L7(2) | 117 | [CTblLib L7(2)](https://www.math.rwth-aachen.de/~Thomas.Breuer/ctbllib/ctbltoc/data/L7%282%29.html) |

前两者来源 ATLAS，n=7 来源 CAS library，目录列出正交及幂映射测试。数据为 GAP 的复数角色表对象，可用 `CharacterTable("L7(2)")`、`Irr(tbl)`、`SizesConjugacyClasses(tbl)`、`Size(tbl)` 读取；Irr 的每一行按同一表的类顺序给精确代数数角色值，类大小用于权重。角色差 D 的每个不可约重数可算 Σ_C |C| D(C) conjugate(χ(C))/|G|；逐行非负即验证全部不可约。必须先准确构造 C_i 的同表类函数并核实对应标签/自同构，而表元数据本身不提供该匹配。本次只定位了表与接口，未运行 GAP 验证或导出原始数组；不能把目录页当作已完成数值证据。

