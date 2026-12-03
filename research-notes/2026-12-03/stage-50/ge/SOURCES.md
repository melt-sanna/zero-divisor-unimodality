# 四端路线计数的题源和查重

核对日期为 2026-12-02。此题是 50 分档的第五个候选。最初四项、排除原因及上一道主攻题的断点均保留在本档候选记录和研究日志。

1. Ge、Štefankovič 的期刊扩展稿《The Complexity of Counting Eulerian Tours in 4-Regular Graphs》§2 定义有效路线集，§5.2 式 (15) 定义区域 \(S\)，第 14 页 Conjecture 1 对所有四端普通四正则构件断言签名在 \(S\) 以内。公开预印本于 2010 年 9 月发布。会议版已有双边链和路线计数，未在所查版本找到这个猜想的编号表述。[预印本和版本记录](https://arxiv.org/abs/1009.5019) · [猜想原页](https://arxiv.org/pdf/1009.5019#page=14) · [期刊 DOI](https://doi.org/10.1007/s00453-010-9463-4) · [会议原稿](https://www.cs.rochester.edu/~stefanko/Publications-new/C23.pdf)
2. 原文定理 6 给出从 \(S\) 到构件签名闭包的包含关系。定理 7 给出指定两构件二元拼接的封闭性。定理 5 关于具有循环邻接限制的图嵌入构件，(0,X,Y) 构造使用模素数的零。三个结果都没有给出所有普通图签名落入 \(S\) 的反向包含。原作者报告至七个顶点的拓扑上做随机局部权重实验。[原文 §3、§5](https://arxiv.org/pdf/1009.5019#page=13)
3. 追查作者学位论文、后续引用、相关六顶点和八顶点模型、转接拟阵、Euler 游走计数与四端签名表述。OpenCitations 对期刊、会议 DOI 分别返回七条、三条记录，有一条指向同一工作的期刊版。2026 年 Whistler 预印本应用的是计数复杂性结论。OpenAlex 和 Semantic Scholar 在本次检索返回限流；文献表不保证穷尽。对原猜想的公开解答、反例或勘误，在已查范围内未发现先例。[各引文与判断依据](priority.md) · [Whistler 原稿](https://arxiv.org/abs/2607.19713)
4. 稀疏改线中的双边链已见原文。两根森林、树和有效电阻之间的恒等式、Wilson 的擦圈游走以及 Nash-Williams 的分割准则同为已有结果。这里另需将有效路线的前三层支撑分类，用两条反向游走的同边碰撞扣除严格余量，再控制高阶支撑。单独的电阻公式不区分任何外部配对。[两根森林与电阻](https://doi.org/10.1016/j.dam.2020.06.031) · [Wilson](https://doi.org/10.1145/237814.237880) · [Nash-Williams](https://doi.org/10.1112/jlms/s1-36.1.445)
5. Cohn–Lempel 型电路数与二元矩阵零度的关系已有文献。通过标记一个四度点得到三种边界计数的矩阵表述时仍须比较这三者的大小。原公式没有给出所需的指数不等式。[Traldi 的扩展等式](https://arxiv.org/abs/0903.4405) · [本项目的具体应用](explore/self-contacts.md)
6. 补查四端 \(K_4\)、偏好转向的独立链长、Euler tour gadget signature、可判定性及 sharp boundary 等组合词。期刊版 §5 明确把定理 5–7 的被引项 [10] 指回 2010 年预印本，第 7 定理只处理二元拼接，至七个顶点的说明使用随机局部签名。其论文既未以有限样本推出 \(K_4\) 的全参数断言，也未给出独立整数链长的停机算法。在已查范围内未发现先例。[期刊版 §5 及文献 [10]](https://www.cs.rochester.edu/~stefanko/Publications/Algorithmica12A.pdf#page=13)

## 2026-12-02　四端边界、三股线路和根间路径

- Ge–Štefankovič §5.2 的定理 6 给出区域的可逼近性，定理 7 给出特定二元拼接的闭合性。固定内部转接后把四个端口邻点化为三正则多重图，再对所有可能内部权重求和，是一次额外的论证。对四点分类及 $1/4$ 界，在已查范围内未发现先例。[原论文](https://www.cs.rochester.edu/~stefanko/Publications-new/J25.pdf) · [定向检索与局限](proof/terminal-shell-sources.md)
- 三股线路使用的 Brauer 图由完美配对组成，拼接时每个新闭圈乘参数，取零可舍去有内部闭圈的项。这是标准图代数。以原论文题名、graph gadget signatures、three strands、2-glue、Brauer pairing、Eulerian tours 和 conjecture 联查。检得的图代数乘法不含经旁路封接后的三个计数之间的二次界。原论文的 2-glue 定理也未将任意三股开关字表示成二元拼接。在已查范围内未发现先例。[Brauer 乘法定义](https://doi.org/10.1007/s00029-021-00697-4) · [本项目具体算式](proof/nonlinear-three-runs.md)
- 固定两条内部顶点不交的路径后，去掉其边权公因子，树对不等式的数值版本可写成拉普拉斯主子式的 Hadamard–Fischer 不等式，经典结果已涵盖该数值版本。逐系数的路径保留单射另与森林换边、全余子式恒等式及根森林负相关工作比对。[检索详情及尚待判断的重叠](proof/forest-pair-sources.md)

## 2026-12-02　平面化的强制交叉与两份走法

平面中间图的三态转移以及二元 bicycle space 与欧拉分拆的关系是文献中的既有工具。强制对角接通的交叉保留原图接线，和逐边保留三种普通状态有不同计数。本项目给出二元电压、电流的逐设置证明和网格的两个已核对递推。[平面中间图与转移](https://arxiv.org/abs/1106.5279) · [二元 bicycle space](https://arxiv.org/abs/1210.7718) · [公式和比较范围](explore/planar-response.md)

关于双份匹配的换接，还查了 windability、双二聚体、匹配门和六顶点模型。已有某些换接恒等式允许闭圈，或控制方向赋值。本题每一个无端口闭圈都会使整份设置失效。随后实际图给出了单个四圈换接乘积的反例。[文献审查](proof/matching-exchange-sources.md) · [图的精确构造](proof/shell-square-correlation.md)


## 端口实稳定性及极值归约的复查

原文定理 6 控制 S 内局部权重的可逼近性，定理 7 控制给定二元接线。任意拓扑上的极值归约还要证明所有纯点退化处有一致的连续延拓。[原文 §5.2](https://arxiv.org/pdf/1009.5019#page=13) · [本项目归约](proof/extreme-boundary.md)

生成树与有向欧拉回路的 BEST 公式、稳定多项式的系数提取和变量部分对称化都是既有定理。Csikvári–Schweitzer 把稳定多项式用于指定入度的定向数；本题对每种定向还需精确的树重数才得到无圈路线数。针对这里的全偶数端路线多项式及其六端推论，在已查范围内未发现先例。不同编码下的先例仍可能存在。[欧拉回路与树的计数公式](https://uwaterloo.ca/math/sites/default/files/uploads/documents/gjcjm1979.pdf#page=5) · [定向计数先例](https://arxiv.org/abs/2006.16847) · [稳定性及部分对称化](https://arxiv.org/abs/0707.2340) · [Rayleigh 判据](https://arxiv.org/abs/math/0605678) · [具体检索与适用范围](proof/matching-exchange-sources.md)
