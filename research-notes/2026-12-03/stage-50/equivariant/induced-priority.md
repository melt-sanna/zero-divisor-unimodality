# Conjecture 4.10: existing theorem covers the target

核查日期：2026-12-02。**结论：在接受 David E. Speyer 2026 年预印本的 Main Theorem 及 Corollary 1 的前提下，Gao–Li–Xie–Yang–Zhang 的均匀逆 KL 强诱导猜想可由既有结果直接推出。** 这不是新的独立 50 分数学突破；归约及有限域比较仍可作为对现有定理的显式应用写出，但不能声称该形状上的 Schur 正性是新证明。本次检索没有独立审稿或形式化 Speyer 的 27 页证明。

## 已有普遍定理及关键的无限变量条件

[Speyer, *L-log-concavity and a proof of the conjecture of Lam, Postnikov and Pylyavskyy*, arXiv:2601.05007v2, Main Theorem and Corollary 1](https://arxiv.org/pdf/2601.05007v2), v1 发布 2026-01-08，v2 修正一处错误、主体不变。给定同长度分拆 λ,μ,λ′,μ′，要求 λ+μ=λ′+μ′，且对所有 a<b，λ′_a−λ′_b 介于 λ_a−λ_b 与 μ_a−μ_b 之间。Main Theorem 只直接给定变量数的 Schur 非负；**不可忽略**其 §1 的反例：有限变量结果不自动意味着稳定对称函数 Schur 非负。Corollary 1 额外要求对每个 a，λ′_a 介于 λ_a 和 μ_a 之间，才得到任意变量数的 Schur 非负。下面目标满足这两个条件。

## 逐项代入：任意间距，不只相邻

[Gao–Li–Xie–Yang–Zhang, arXiv v1 Theorems 4.6–4.8 and Conjecture 4.10](https://arxiv.org/html/2307.10539v1#S4.SS3) 给出均匀 Q 的第 i 系数对应形状 (m+1,2^i,1^(d−2i−1))，定义范围 0≤i≤floor((d−1)/2)。m≥1 时转置为

    α_t=(d−t,t+1,1^(m−1)).

令 1≤i≤j，且 j+1 仍在非零支撑内；目标的 Schur 形式是 s_(α_i)s_(α_j)−s_(α_(i−1))s_(α_(j+1))。取 λ=α_(i−1), μ=α_(j+1), λ′=α_i, μ′=α_j。四个分拆的每个坐标和都相同。各坐标关于 t 为仿射函数，其任意两坐标之差也为仿射函数；由于 i−1≤i≤j+1，故 λ′ 的每一坐标及每一对坐标差都落在端点范围内。Speyer Corollary 1 的全部假设因此成立，对 j−i 任意大均适用，而不是只处理 j=i。ω 转置自同构保 Schur 正性，故原始 Q 的形状也得到所需不等式。i−1 或 j+1 落在支撑外时按多项式系数为零，相关一侧自然有效；m=0 的布尔情形须单列，Q 常数 1，不把形式上的 1^(m−1) 当分拆。

## 从 Schur 正性回到猜想的两部分

原文 §3 的 Frobenius 特征与诱导积对应关系把 S_(m+d) 的强诱导差转为普通 Schur 乘积差，而非 Kronecker 内积。[同文 Proposition 2.4 和 §4.3](https://arxiv.org/html/2307.10539v1#S4.SS3) 的有限域 unipotent comparison 把对称群诱导乘积的 Schur 系数对应到 GL 的 Harish–Chandra/parabolic induction 乘积。对上述每个 i,j 的差逐项应用同一比较，两个已命名部分均随之得到；GL 侧还必须遵照论文的原始作用与诱导定义。原文只验证相邻，强指标在这篇 2023 预印本中是其 Conjecture 4.10；[作者后续 PDF](https://cfc.nankai.edu.cn/_upload/article/files/fb/a2/df165b9441feb2b55824b980050a/22343efd-6b66-4b20-a752-395abf33a9ff.pdf) 称 Conjecture 4.11。Speyer 本文一般定理早已覆盖全部必要形状，即便他未特别提到该拟阵猜想。

## 其他既有方法的范围

原 2007 [Lam–Postnikov–Pylyavskyy](https://arxiv.org/abs/math/0502446) 的排序及 meet/join 只覆盖其具体操作；它们处理平方及若干平衡，但不能仅凭标题断言覆盖任意大 j−i。Speyer 解决了更一般的 LPP 区间判据，直接包含上述仿射线，因此不必再假定这些特殊排序一步推出全部情况。关于 Chari–Fourier–Sagaki/Fourier 权对的简单根关系，本次没有找到足够可靠的原始精确假设并验证全面覆盖；不能据此单独做优先权判断。**不需该额外定理**，Speyer Corollary 1 已足够。

Speyer 结果是公开预印本声明，不表示本文已通过 Lean 或独立专业审稿；若评分要求 Lean 对底层定理全部 formalize，引用纸面定理不等同该项验收。但把此猜想作为仍需新数学解法的候选会忽略现有文献。之前 nearby-sources.md 将其列为待进一步评估的备选，应以此条更新为准。
