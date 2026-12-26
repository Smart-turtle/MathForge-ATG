# 数域、比较与筛选

本页 A1–A5 用自然对数。A6 的传递改用比特。记号按来源分开，不能从一个存在性定理中抽 H，再从另一个定理中抽 P 拼接。各条以标注的预印本陈述为依赖。

## A1 先决定需要哪种“同时”

|问题真正需要的对象|优先查|允许使用的结论|禁止的替换|
|---|---|---|---|
|包含无穷处的局部操作、连续性、Hodge 输运|`AC thm:Aprices`|全虚数域上存在一个 H。给定 λ>0 后每处有平移不变概率分布，同时适用于所有非零 K 张量|不保证跨尺度耦合。若扩到 K(i)，检查原问题能否下降|
|任意数域、某个张量可选最优的有限处上界|`ERH r:input`|代数闭包上的 H，固定域和尺度，逐张量取可容许泛函上确界 $B_v$|上确界未必达到，也不给所有 T 一个共同近优实现|
|多个张量、扩域、多个尺度要共用选择|`SAC thm:A3`|各素数在 $(v,P_1)$ 上的一套概率律。支撑上全体 T 和尺度同时成立|没有自动的无穷处随机函数，不能把期望说成每个样本|
|星形空间的积、局部稠密子域、统一的平均|`ELL ares:3.2` 和 `ELL ares:3.11`|固定数域和局部嵌入、整数 t≥1、尺度 1/t，局部族上的正规化正线性平均|平均不自动可数可加。一般点集求和代价只有 $O_S(\ln m)$，共同 apartment 才用精确直和律|
|随参数变动的多项式、截去某些指数|`SAC prop:A4`、`SAC thm:A5`|Gauss 扩展与逐地方形变预算|不能以单次系数最大值替代所有幂的极限|
|特殊嵌入接近标准目标且其他地方能节省|`ATG thm:archimedean-transfer` 或 `ATG thm:A3`|在整套增长假设下排除一列张量|不能只凭一次逼近或少数特殊点得矛盾|

快速判断两个局部最优值是否能同时实现。可行对若只有 (0,1) 与 (1,0)，逐坐标上确界是 (1,1)，没有一个实现能同时接近它。要在一个样本比较多项，使用带共同分布的比较，再加总损失。需要正线性平均时，有限并的估计仍可用，不可擅用概率极限定理。

## A2 单位、操作和对角阵

对 $v\mid v_0$，$n_v=[K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]$，$|p|_v=p^{-1}$，每个底地方上权重和为 1。无穷处每对共轭嵌入只算一次并含局部次数，或对全部嵌入平均。$F_v$ 在无穷处为系数 Euclidean 范数，有限处为最大范数。非零 T 的高度 $h(T)=\sum_v n_v\ln F_v(T)$，乘积公式给 $h(cT)=h(T)$。有理数组清分母后除公因子得本原整向量 a，则 $h=\frac12\ln\sum a_i^2$。区分 $h_\infty$ 只计无穷处，未必缩放不变。A6 使用的 size 也不同。

`AC thm:Aprices` 的 H 是普通几何泛函的自然单位值。局部 $P_v(c)=\lambda\ln|c|_v$，对乘积相加，局部算子范数 ≤1 的单点映射不增，移动一条 d 维腿至多增加距离乘 $\ln d$。直和合并规则
$$\mathrm{soft}_a(z_i)=a\ln\sum_i\exp(z_i/a),\qquad\mathrm{soft}_0=\max.$$
H 与有限处取 $a=W(S)$，无穷处 P 取 $a=W(S)+\lambda/2$。上述单点映射可含任意旁观腿。继承一般 K 线性算子 L 的增量上界时，要先证对 $L\otimes1$ 的**所有**非零输入及任意额外腿，全局增量 ≤b，才得局部增量 ≤$b+\lambda\ln\|L\|_v$。

例　两点距离 a>0，$T=\operatorname{diag}(t_1,\ldots,t_d)$，去掉零系数。$H=a\ln d$，$P_v=\mathrm{soft}_{a_v}(\lambda\ln|t_i|_v)$。特别在 $\mathbb Q(i)$、$a=\lambda=1$、$T=\operatorname{diag}(1,3)$，3 上为 $\ln(4/3)$，其他有限处为 $\ln 2$，无穷处为 $\tfrac32\ln(1+3^{2/3})$，高度为 $\tfrac12\ln10$。任意可逆矩阵可用于**全局**化简。局部要保持值，须双向收缩。两点无穷处可用酉变换作 SVD，有限处用赋值环上可逆的左右变换及分母缩放作 Smith 分解。

## A3 预算变成存在性或矛盾

AC 对所有非零 K 张量给
$$P_v(T)\le H(T)+\lambda\ln F_v(T),\qquad
\sum_v n_v(\mathbb E P_v(T)-H(T))\ge0.$$
逐项定义 $\Delta_v=H+\lambda\ln F_v-P_v\ge0$，相减得 $\sum n_v\mathbb E\Delta_v\le\lambda h(T)$。若所有候选地方都强迫某测试 i 有期望损失 ≥$\tau_i>0$，候选质量至多 $\sum_i\lambda_i h(T_i)/\tau_i$。严格超过时选出一个地方让每个测试期望损失都严格小于阈值。若需同一个实现，必须确有共同律，把坏样本的测度纳入同一并集界。不能把某处均值小于 τ 解读为处处小于 τ。

`ERH r:input` 的乘积式是
$\sum_{v\nmid\infty}n_v(B_v(T)-H(T))+\lambda h_\infty(T)\ge0$。
取上确界的候选 P 必须在**所有**非零张量上满足局部上界。`SAC thm:A3` 则对每个素数在代数闭包上选 $(v,P_1)$，限制到 K 的地方边缘权重为 $n_w$，同一个样本定义
$$P_\lambda(T;x)=\lambda P_1(T;x/\lambda).$$
非零代数整数系数 T 在整个支撑上满足 $P_\lambda(T)\le H(T)$，且
$\sum_p\mathbb E_{\lambda,p}(H-P_\lambda)\le\lambda h_\infty(T)$。
外层已按 p 取期望时不要重复乘 $n_v$。对非整 T，`SAC eq:A-local-dom`、`SAC eq:A-global-dom` 给条件于具体有限处的版本
$$P\le H+\lambda\ln F_v,\qquad
\sum_{\rm fin}n_v\mathbb E_v(H-P)\le\lambda h_\infty(T).$$
原损失 H−P 可能为负，改用非负 Δ 或先清分母。例 $T=1/3$ 在 3 处 $H-P=-\lambda\ln3$，不能径直删去该处。ELL 有限集版也要求包含所有非整地方。

**经常需要的改进**　`AC prop:Abridge`。两组指定腿每侧维数乘积同为 d，各向左、右平移 g>0 得 $T'$。$m=H(T)+2g\ln d-H(T')\ge0$。取 Σ 为无穷和 2 上诸处，则
$$\sum_{v\in\Sigma}n_v(\mathbb E P_v-H)+\lambda\sum_{v\notin\Sigma}n_v\ln F_v
\ge \tfrac{\lambda}2\ln d-2m-g\log_2d\,\ln\cosh(\lambda\ln2/g).$$
最后一项绝对值 ≤$(\ln2)\lambda^2\ln d/(2g)$。只有把移动损失 m 和这项都控制好，才能利用 $\sqrt d$ 增益。不要把 m 当作 Δ。

## A4 多项式与 Newton 截断

取非零多项式张量 T，d 个变量，总次数 ≤D。`SAC prop:A4` 给
$$f_n=\frac1n\max_e\{\Pi([X^e]T^{\otimes n})-t\cdot e\},\qquad
|\Pi_t(T)-f_n|\le\frac{W(S)}n\ln\binom{nD+d}d.$$
指数向量 e，零系数值 $-\infty$。固定 d,D 时误差趋零，变化时重新估计。单项式 $T=X^\gamma T_0$ 给精确值 $\Pi(T_0)-t\cdot\gamma$，可校验负号。

`SAC def:budget`、`SAC thm:A5`。T 在 $\mathcal O_K[X]$ 上，$C=H_t(T)$。所有无穷处纳入有限集合 B。每个 v∈B 选 $S(X,U)$ 满足 $S(X,d)=T(X)$。每个状态 i 只保留 U 的某个前缀为变量，其余代入 d，质量 $m_i\ge0$，权重增量 $w_i$ 在已代入坐标为零，$C_i=H_{t+w_i}(S_i)$，t 在 U 补零。
1. 逐坐标核 $\rho\ge(0,\ln|d|_v)+\lambda^{-1}\sum_i m_i w_i$。无穷处用半径 $e^\rho$ 乘积圆上范数 ≤$e^M$，有限处各系数范数 ≤$\exp(M-\rho\cdot e)$。
2. 记 $G_v=\lambda M+\sum m_i(C_i-C)$。则
$\sum_{v\notin B}n_v\mathbb E_v[C-P_t(T)]\le\sum_{v\in B}n_v G_v$。
3. 无形变、所有嵌入单位圆乘积上界 $e^M$ 时得到总预算 λM。例 $T=A+XB$，各嵌入 $\|A\|_F,\|B\|_F\le1$，三角不等式给 λ ln2。逐嵌入正交时可减半。系数整性和非零条件仍需证。

## A5 选取统一参数

先把误差除以欲保留的主项。对幂 $T^{\otimes n}$，H、单个 P、h、同一实现下的 Δ 都恰乘 n。若每次都引入 $m_n$ 项普通求和，则记下 $W_n\ln m_n$ 以及局部操作的范数成本。不能仅说“取高次幂吸收误差”。例如主项 $cn$，$W_n=\sqrt n$，$m_n=\lceil e^{\sqrt n}\rceil$，此项与 n 同阶。筛选测试数随 n 增长时，也要实际比较阈值和总预算。无共同选择、非负性缺失、严格余量为零时，返回具体缺口。

## A6 多项式证书与传递（改用 log₂）

先读 `ATG sub:A1`、`ATG def:A-certificate`、`ATG sec:multiplier`。参数 J→∞。poly 以 J 计，P 超多项式且 log P≤poly。非空共享指标乘积 X，S 为其支撑并，$1\le W(S)\le3$，$\log D_X\le\mathrm{poly}$，$w=w(X)$。变化数域需 $\log[K:\mathbb Q]$、对数根判别式均 ≤poly。size 取无穷处 $\log^+$ 最大值加有限处 $\log^+$ 的加权和，数组共同算分母。证书 $\Phi(z)=V$ 的 $\Phi$ 为整系数多项式张量，**所有复赋值**价格上确界 ≤u。总次数、每项系数 ℓ¹ 范数加一的对数均 ≤poly，给定参数的 $\log^+$ ≤$2^{\mathrm{poly}}$，统一取界。每个网络局部映射的条目可作参数。只在特定参数发生的消去不够。

两类反证均需 $1/\mathrm{poly}\le g=o(1)$ 及特殊嵌入与 X 的绝对 Frobenius 距离 ≤$2^{-P^{1/5}}$。
- `ATG thm:archimedean-transfer` 主版本。size ≤H，$P\le H\le2^{\mathrm{poly}}$，每个嵌入有 $w+1$ 证书。除特殊地方外总权重 ρ>0 的无穷处可用 $w-g$ 证书逼近 Q 位，$Q\le2^{\mathrm{poly}}$ 且 $\rho Q\ge H/g^4$。则不存在这样的序列。模接近替代版本须回读原文。
- `ATG thm:A3` 有限处版本。必须先读其前固定参数空间。$P\le H\le P\,\mathrm{poly}$，$Q/P$ 超多项式，$\log Q\le\mathrm{poly}$，总 size ≤H。固定底地方之上的总权重至少 $1/\mathrm{poly}$，每处 $h_v(T)\le H$，相容局部点处有 Q 位多项式逼近，原坐标次数 ≤P、联合系数 size ≤$Q\,\mathrm{poly}$。任意大的固定 C，充分大 J，每个这些 v、每个复嵌入都要在对应多圆盘基测度至少一半的子集上每张分支有 $QJ^C$ 位、$w-g$ 证书的逼近。多项式、g、证书界不依赖 C。不得只凭“Q 很大”调用。
- 共线可看 `ATG cor:line-transfer`。若缺口是节省 g 的来源，两阶段读数网络查 `ATG lem:B1` 与其前全部格式、负载、群阶、范数及相对秩限制。
