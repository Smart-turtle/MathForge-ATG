# 从比较到应用

按任务取一节。引用下文的研究结论时应标明所依赖的预印本或核对后的形式声明。需要重证时把目标分解到可独立证明的输入，不能引用目标的等价命题循环证明。记号用自然对数。

## W1 扇区、频率和窗口

`SAC def:sector`、`SAC def:C3`。固定竖直单位向量 e，方向 n 在 $n\cdot e>0$ 内的正长度闭弧 I 上。$n'=n/(n\cdot e)$，$\xi=rn'$，$r=\xi\cdot e>0$ 区别于欧氏长度。温度是 $n'\cdot x$，角质量 $d\omega=(n\cdot e)d\theta/2$。说上下文供应一个读数，必须在**每个扩展**中附加该读数的增量都为零。当前增量恰为零还不足够。

- `SAC thm:F6`、`SAC lem:F7`、`SAC thm:G1` 的局部极限中，底 A、位置 B、分数 s>0 的查询容量为 $\int_I(\xi\cdot(B-A)-s)_+d\nu$，旋转不变测度在单位投影的正尾为 $1/(e^z-1)$。全方向单位位移的积分为 $-\ln(1-e^{-s})$。轮廓使用 $d\mu=r\,d\nu=\phi(\|\xi\|)d\omega\,dr/r$，$\phi(0)=1$，远处指数衰减。标量底 a 时查询轮廓为 $\max(a,n'\cdot B-s/r)$。
- `SAC def:Iwindow`、`SAC thm:I1` 的重标度极限中，窗口 f 有界可测、≥a，只在紧的正半径区间离开底。改用 $d\mu_*=d\omega\,dr/r$。容量 $\int(f-a)d\mu_*$，已知 f 后读 g 增量 $\int(g-f)_+d\mu_*$，并与交分别取最大和最小。底升至 h 时裁为 $\max(f,h)$，乘标量 c 的拉回将 f 降低 $k(c)/r$ 再截到底。无穷赋值给底。无限尾不能从第一种测度直接搬过来。
- 例　e 竖直，扇区相对 e 的角度在 $[-\pi/6,\pi/6]$，$\omega=1/2$，底为 0。f 在 [1,4] 高 2，g 在 [2,8] 高 3。f 容量 $\ln4$，给定 f 再读 g 的增量为 $(\ln2+3\ln2)/2=2\ln2$。区间先切成端点不重叠的段再算，不能直接相减总容量。

## W2 乘法与高阶读数

1. `SAC thm:Hmonomial` 处理 $x_i^{m_i}$ 的积。上下文相同、输入有对应扇区和已供应的轮廓、输出扇区含全部输入。设 $E_f(\xi)=rf(\xi), E_f(0)=0$。对每个正整数分拆 $m_i=\sum_j d_{ij}$，在每个允许动量（含零）上证明
   $$E_g(\sum d_{ij}\xi_{ij})\le \mathrm{val}(\prod_i m_i!/\prod_{i,j}d_{ij}!)+\sum d_{ij}E_{f_i}(\xi_{ij}).$$
   满足才由此推出输出 g 的供应。平方需同时测 $2\xi$ 与 $\xi+\eta$，后者多 $\mathrm{val}(2)$。窗口的逐点代表、有限域折叠分别看 `SAC thm:I1` 和 `SAC thm:Ifold`。
2. `SAC thm:K1`。重标度极限中，两个**新鲜独立**且在每个有限层均匀于全环的变量在底零读取。权重正且和为 1，按仿射 $n'$ 坐标有 $m_1 I_1+m_2 I_2\subseteq J$，各为同一扇区内的子区间。乘积上读 J、半径 (A,B)、高度 T>0 的窗口，增量至少 $T\ln(B/A)/(m_1/\omega_1+m_2/\omega_2)$。同一变量重复不能当作两个独立输入。一般多项式另查 `SAC thm:L6`，有限域乘积查 `SAC thm:M1`。
3. `SAC def:jet-data`、`SAC def:admissible`、`SAC thm:N1`。设 $b\lambda_b=\kappa>0,v=\kappa\ln p$。固定非分歧扩张剩余域大小 $q=p^f$、最大阶 k、能量 E>0，先定整数 $L>k+E/v$ 和 $Z=\mathcal O_q/p^L$，核对 `SAC eq:Nembedding`。矩形 D 满足 $0<D_-\le D_+$、比值 ≤q，顶 t≥a，$D_+(t-a)\le E$。第 j 阶容量 $j\omega(I)\ln(D_+/D_-)(t-a)$，$1\le j\le k$。若又 ≤v，在 $f_0\mid f$ 的子环，半径比恰 $p^{f_0}$ 且已在底读过时，等价于在顶读模 $p^j$。只有比值而无能量条件不够。
4. `EMW F:PF` 从测量过渡到乘积公式。查 `EMW F:tests`、`EMW def:modes`。限定可数稠密端点、同一系统、常顶测试和指定的模式与位移，有限地方集合须收齐窗口参数非整之处。逐点的整测试无增益上界不等于加权平均的全局比较。不要用任意窗口函数代替常顶测试。

## W3 射影直线和幂和

`ASH thm:opening`。先固定有限 Galois 域 E，$x\in E\setminus\mathbb Q$。有限处令 $\nu_v=-\ln|\cdot|_v,\ c=|\nu_v(x)|$，取 $t=x$ 或 $1/x$ 使之整。按 `ASH --lines 270-341` 的 $A_{\rm inf}$ 一阶提升定义 $d=\min(c,\nu_v(\partial t))$，$\partial$ 来自代数提升与乘法提升之差除以核生成元后求值，不是普通导数。
$$b_T(c,d)=d-\frac{(\sqrt{T\max(d,0)}-\sqrt{2c-d})_+^2}{T-1}.$$
$h_2(x)$ 为 (1,x) 的 Euclidean 射影高度。有限处 $\sum n_v b_2(c_v,d_v)<2h_2(x)-0.8588$。x 全实还可用 $\sum n_v b_3(c_v,d_v)<2h_2(x)-1.3753$。非分歧处写 $t=p^m u$，若 $p\mid m$ 则 $d=m\ln p$，否则 $d=(m-1)\ln p$。分歧处 d 可以负，不能丢弃。奇素数、$t^2=p$ 时 $\partial t=1/(2t)$ 给 $d=-(\ln p)/2$。有理 x 不可直接代入。

一般 `ASH thm:E` 先查 L∈SL₂(ℝ)、标旗、权重、阶、标记、度量与稳定性。把 $n_vw_v$ 给旗线，把 $a(u)dR(u)$ 均分给标记的 Galois 共轭，每条线上累计质量 ≤总量的一半，等号允许。按原文计算局部自相交修正以及无穷处同号、反射项后才用
$\sum n_v(G_v-w_vh(\alpha_v))\le\int a(u)h(P(u))dR(u)+(C_P(a)+D_P(a))/2$。非有理标记的其他版本看 `ASH thm:W-stability`。

应用时区分两个素数乘积。
- `EMW I:main`、`EMW I:gap`。整数 $n>d>0$，若 $n-d,n,n+d$ 全部 powerful（每个素因子次数至少 2，含 1），文中给 $d\ge3$ 且 $52d>n^{1-3/\sqrt{10}}$。其 $P(m)=\prod_{p\parallel m}p$。$d=3$ 通过这两个必要条件不足以证明存在。
- `BEAL thm:orders`。两两互素、非零、有符号和为零的三项 $T_i$ 都 3-full，令 $M=\max|T_i|,\ P(T)=\prod_{p\ge5,\ v_p(T)=3}p$。文中给 $M<2^{65}P(T_iT_j)^{37500/5027}$（任一对）及 $M<2^{42}P(T_1T_2T_3)^{17550000/4362877}$。两项除 3 外的素因子都至少四重时另得 $M<2^{57}$。例两个指数 ≥4 的幂给前一个乘积 1。要排除小解仍需进一步论证。`BEAL thm:beal` 本身是正整数底、三个指数均 ≥3 的幂和必有公素因子，不能从任意 3-full 数倒推它是一个幂。

## H1 Hodge 与周期

- 写出下降过滤、权、比较映射的方向和基。纯权 w 有 $F^p=\oplus_{a\ge p}V^{a,w-a}$，共轭交换两指标。检查 $\nabla F^p\subset F^{p-1}\otimes\Omega^1$。`AC thm:cloud-metric`、`AC thm:cloud-center` 的小空间有仿射 1-Lipschitz 中心映射，张量积分量的平方距离相加还须加 $2\langle\Delta c_1,\Delta c_2\rangle$。中心不变或变化正交才可消去。位移 3、4 一般只能约束在 [1,7]。
- `AC thm:grid` 是按反对角线、共轭与饱和步长控制的渐近网格。`AC thm:transport` 不是任意两组 Hodge 结构之间的等距定理。逐条读 `AC sec:H1a` 至 `AC sec:H1c`。检查固定的权零极化整变分、穿孔直线与二进层、单值群生成向量及对偶、紧图、弧系数的统一高度和参考/比较两组嵌入。$r=\ln k,\ k^{7/10}\le S\le Ck$，嵌入组质量 ≥δ，须 $1+\ln k+h_b+A=o(\delta S)$。有限测试在同一选择下、按指定超滤子和信号单位取极限，两侧平方位移极限相同且 ≥$2\lim H(gE\mid E)/r$，E 仅读块线上非负位。比如条件熵 ≥$cr+o(r)$，另一侧平方位移上极限 <2c 即矛盾。不可把平方直接去掉。
- `MP sec:M1` 的 compatible presentation 用 Tate 对象、光滑拟射影簇或文中对的上同调，经有限和、积、子商，在 Betti 混合 Hodge、水平代数 de Rham、算术二进三种实现下相容。`MP thm:period-orbit` 对数域点，c 为 Betti 到 de Rham。令 G 是二进 Galois 像 Zariski 闭包单位分支的有理模型，代数系数多项式在 $c^{-1}$ 消失则在 $G(\mathbb C)c^{-1}$ 消失，故 $\operatorname{trdeg}_{\overline{\mathbb Q}}\overline{\mathbb Q}(c)\ge\dim G$。证明特定关系不成立可找一个轨道点使多项式非零。把下界升级到等号要另给上界。别把 G 任换为更大的群。`MT thm:mt`、`MT thm:mixed` 各查对象。

## H2 直接使用应用前的归约

- `SC sc` 或 `PS thm:main`。先证输入元组的有理秩 r。复数或 $p$ 进指数在严格开圆盘 $|z_i|_p<p^{-1/(p-1)}$ 内相应给 $\operatorname{trdeg}_{\mathbb Q}\mathbb Q(z,\exp z)\ge r$。若指数已代数且输入个数恰 r，才立刻得输入代数独立。例 $\ln2,\ln3$ 的有理线性关系清分母再指数化，由唯一分解排除，故依 SC 两者代数独立。$\ln2,\ln4$ 不能如此推出。$p$ 进对数分支和秩另核 `LG thm:padic-logarithms`、`LG thm:regulator-ranks`。
- `MZ thm:headline`、`MZ thm:hoffman`。文中关于 π 和奇 ζ 的独立性仅涉及每个有限子集。偶值有已知关系。多重 ζ 按递增索引、末项 ≥2，换文献先核顺序。2、3 字的计数 $a_w=a_{w-2}+a_{w-3}$，空字给 $a_0=1$，负指标零。计数本身不证明线性独立。
- `ABC thm:abc`。互素正整数 $a+b=c$，ε>0，$N=1+\lceil1/\epsilon\rceil$。文中 $c\le\max(\mathrm{tow}_6(10^{15}N),\mathrm{rad}(abc)^{1+\epsilon})$，从参数起迭代六次 $x\mapsto2^x$。先比较对数，不构造塔。小 c 不能直接去常数。
- `VO thm:vojta`。光滑、固有、整的数域簇，几何正规交叉约化边界 D，大线丛 A。模型、S、高度表示、次数界 r、正有理 ε 固定。例外真闭集外 $[K(x):K]\le r$ 时，$h_{K_X+D}\le d(K(x))+N_S^{(1)}+\epsilon h_A+C$。截断计数每处最多一次，保留判别式。例外集不能忽略。`ZP thm:main` 是固定混合 Shimura 簇与嵌入下按次数控制所有最优子簇的次数和，实际列举另查 `ZP thm:list`。
- `ERH a:regular`、`ERH a:excess` → `ERH r:input` 与 `ERH r:residue` → `ERH r:bound` 对所有可容许族给 $e(T)\le o(1)$。`ERH r:construction` 对**同一对**泛函、充分大固定 q 造 $e(T)\ge(\Delta\ln q/100)\lfloor\sqrt{\ln m}\rfloor-o(\sqrt{\ln m})$，Δ>0。核对正则化、参数先后与解析还原后才回到 `ERH r:main`。有限读数、数字与掩码分别找 `ERH t:read`、`ERH a:digit`、`ERH r:masks`。定义的 J 不能自行替换为任意有限域谱点。
- `ELL st:1.1`、`ELL st:1.2` 和 `BSD thm:main`。区分椭圆曲线算术归一化中心 1 与 Dedekind ζ 的 1/2。BSD 用 `ELL ares:3.2` 的同一组平均，参见 `BSD --lines 5712-5736`。有理数域椭圆曲线的秩等式拆成 `BSD thm:rank-upper` 和 `BSD st:15.2` 两向。数域上的 Sha 有限性见 `SHA thm:main`。一般首项公式不能由秩等式与有限性单独推出。全局函数域的版本另查 `TATE thm:bsd`，除子版先对齐 `TATE thm:tate` 的维数和系数。
