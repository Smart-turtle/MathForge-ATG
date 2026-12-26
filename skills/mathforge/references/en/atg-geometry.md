# Placed tensors and arithmetic comparisons

Use base-two logs except in G6. The deeper comparisons depend on the cited manuscripts. Match the field, normalization and order of limits before applying them.

## G1 Write down the actual restriction

Record the field, based local spaces, sites and allowed maps. A leg is a factor. Repeated occurrences of one label make one hyperedge. Only independent labels multiply. Pad absent sites with a trivial leg. Equal legs at a single site may be compressed via a diagonal embedding and a left inverse. Recheck norm, lattice and ambient dimension after any compression.

$U\preceq T$ requires one local map per site taking $T$ to $U$. Give a coefficient identity or explicit maps for a construction. A cross-site trace requires a wire and contractions at its ends. A $d$-leg can be moved distance $l$ at cost at most $l\log_2d$.

For $D_I(d)=\sum_{j=1}^d\bigotimes_{x\in I}e_j$ with $I$ nonempty, let $Y=\bigotimes_\nu D_{I_\nu}(d_\nu)$. Then $N=\|Y\|_F^2=\prod d_\nu$ and the original number of slots is $D_Y=\prod d_\nu^{|I_\nu|}$. Zero padding changes the latter. The rank across a cut equals the product of dimensions of the labels meeting both sides. Freeze the other labels for disjoint identity blocks. An empty cut has rank one for a nonzero tensor.

Restriction cannot increase rank. Products multiply ranks and sums give an upper bound by addition. On a tree, with arbitrary local maps, the subtree ranks are simultaneously sufficient wire dimensions. Root the tree, take bases of the subtree images and expand each basis in the tensor product of its children's images and the local factor. Cycles need a separate argument.

## G2 Euclidean price and spectra

For a finite set in a real Hilbert space, work in its affine span. For standard Gaussian $g$ use $W(S)=\sqrt{2\pi}\,\mathbb E\max_{x\in S}g\cdot x$. This is zero on a point, length on a segment and half the convex hull perimeter in the plane. Interior points have no effect. Use the Gaussian formula in higher dimensions. The shared product price is $w(Y)=\sum W(I_\nu)\log_2d_\nu$.

Fix a compatible ordinary spectrum on the whole Euclidean flat. At positive diameter $H=W(S)\log_2\varphi_S$. The spectral point respects restriction, multiplies on products, adds on direct sums split at **every** site, and takes value 1 on nonzero simple tensors. $H$ takes $-\infty$ on zero and 0 on nonzero tensors at one point. Padding preserves $H$ but can change $\varphi$. Such systems agree on $H(Y)=w(Y)$. Other tensors may depend on the system. Check invariance or homogeneity separately when needed.

Merge a direct sum locally to bound an ordinary sum. After eliminating auxiliary legs use the common output set, $W=W(S)>0$, and branch upper bounds $c_j$:
$$H(\sum U_j)\le W\log_2\sum_j2^{c_j/W}\le\max c_j+W\log_2 m.$$
An internal summation index can often be encoded by one wire. Treat zero width separately. The pointwise supremum $\mathcal P_k$ inherits the upper bounds, subadditivity for products and homogeneity on powers. Its lower bounds need not hold at each spectral point.

For a unit equilateral triangle, two binary wires on a tree implement $D_{ABC}(2)$ by mapping $e_i\otimes e_j$ at the joint to $\delta_{ij} e_i$. With integer dimensions only on the triangle edges, cost below 2 affords at most one nontrivial wire. An isolated vertex precludes the target. The geometric lower bound 1.5 alone leaves this issue open.

[`EG-intro thm:main`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L39-L58) · [`EG-ew thm:flatlaw`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L161-L166) · [`ATG spatial:thm:flatlaw`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L819-L826) · [`ATG eq:A-sum`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5629-L5647)

## G3 Partially readable labels

Suppose at each site of nonempty $A$ the support splits into $q$ matching blocks $T_j$. Outside $A$ overlap is allowed. Extending the label to $B$ increases the price by at most $(\delta(A\cup B)-\delta(A))\log_2 q$. For a distribution on the nonzero blocks,
$$H(T)\ge\delta(A)h_2(p)+\sum p_jH(T_j).$$
Here $h_2$ uses bits and $\delta=W$ on a flat. For positive $\delta(A)$ choose weights proportional to $2^{H(T_j)/\delta(A)}$. A locally readable partition gives no general full direct-sum identity. For the midpoint inequality check the geodesic spectral setting first.

[`ATG spatial:cor:partial-label-entropy`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L750-L761) · [`ATG spatial:thm:cat0-midpoint`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L714-L721)

## G4 Subgroup codes and cut integration

For a subgroup or coset $C$ in a product of finite abelian groups, put unit coefficients on its words over any field. Translate to include zero and verify difference closure. Nonempty row supports are equal or disjoint across cut $B$, giving $r(B)=|\pi_B C||\pi_{B^c} C|/|C|$. For a linear code, use generator submatrix ranks to count projections. For each ordinary system on the entire flat,
$$H(T_C)=\tfrac{\sqrt{2\pi}}2\mathbb E_g\int_{\mathbb R}\log_2 r(\{j:g\cdot x_j>t\})\,dt.$$
On a line sum each gap times its prefix log-rank. In the plane radial integration leaves a factor $1/4$. Split angles at normals to point differences. Within each sector the projection order is fixed. Integrate each gap against $(\cos\theta,\sin\theta)$ using primitive $(\sin\theta,-\cos\theta)$. Ties contribute zero. The `code` command implements this.

Test the scope with points 0,1,2. Take the full direct sum of one binary wire on the left and another on the right, with trivial third legs before splitting. The price is $2\log_2(2\sqrt2)=3$. Each prefix rank is 3, so blind cut integration would yield $2\log_2 3>3$.

[`ATG thm:code-cut`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7023-L7039)

## G5 Exact sums, degenerations and limits

For an exact sum of $m_n$ terms giving $Y^{\otimes n}$, a branch must cost at least $nw(Y)-W\log_2m_n$. The loss per copy vanishes if $\log m_n=o(n)$. For a fixed Laurent degeneration clear negative powers first. If the resulting polynomial has degree $D$ and price at most $c$ for every nonzero parameter, interpolate its $n$th tensor power at $nD+1$ nonzero points of an infinite field. Then $H(V_0)\le c+W\log_2(nD+1)/n$. Control the degree explicitly for a varying family. A general approximation need not admit this interpolation.

[`ATG sub:A1`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5588-L5606)

## G6 Scored exterior powers

Here use natural logarithms. Suppose $s$ columns span $K^r$. Assign each column $i$ a subset $S_i$ of $n$ colors. Coefficients are signed determinants of the corresponding $v_i\otimes e_j$, zero unless there are $rn$ entries. Feasible sectors $k_i=|S_i|$ are sums of $n$ basis incidence vectors. Maximize $(\ln2)H(T_n(k))+\sum t_i k_i$ over nonzero sectors to get $M_n$. For rotationally invariant $Z$ with unit-projection tail $1/(1+e^u)$,
$$F=\mathbb E\max_{\text{bases }B}\sum_{i\in B}(t_i+x_i\cdot Z),\qquad 0\le nF-M_n\le sW\ln(n+1).$$
For the same draw of $Z$ sort by descending weight and greedily keep columns increasing rank. Two equal nonzero columns at distance $a>0$ give $a\ln(e^{t_1/a}+e^{t_2/a})$ by integrating the logistic tail. At zero distance take the maximum. Budget truncation and integration errors separately.

[`ATG thm:scored-exterior`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7462-L7477)

## M1 Identify the comparison

Separate exact restriction, finite two-error approximation, the asymptotic modular preorder and the blocked number-field preorder. A finite estimate alone does not give an asymptotic preorder.

For based dyadic tensors on the same two or more sites, for each $\epsilon>0$ and positive integer $c$, for all large $n$, at most $2^{\epsilon n}$ direct copies of $Y^{\otimes n}$ must restrict to $P_n$. The residual $X^{\otimes n}-P_n$ splits into multiples of $2^{cn}$ and entrywise error at most $2^{-cn}$. Map denominators and magnitudes are bounded by $2^{O(n)}$ for each fixed test. In compositions budget outer amplification and denominators before choosing inner precision. The spectrum criterion quantifies over all modular points.

For the blocked preorder keep integral representatives, every seed partition, bounded coarsenings per term, a uniform finite table of maps, errors at all archimedean places and the dyadic scalar. Trace the modular flat, diagonal, flux and hyperedge lemmas separately. For one cut, [R1](atg-rank.md) gives a direct argument.

[`ATG modular:def:modorder`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L938-L949) · [`ATG modular:lem:strict`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1057-L1064) · [`AC def:Ablocked`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L580-L600) · [`ATG modular:thm:flat`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1279-L1281) · [`ATG modular:thm:diagonals`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1483-L1502) · [`ATG modular:lem:flux`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1741-L1758) · [`ATG modular:thm:modular-hyper`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2030-L2064)

## M2 Geometry with two errors

Assume $Y=Z+G+L$ in standard shared-product format. Entrywise $Z\in D^{-B}\mathbb Z,G\in D^Q\mathbb Z$ for even $D\ge2$, integers $B\ge0,Q\ge1$. Put $e=\|L\|_F/\|Y\|_F$. There is no norm bound on $G$. Write $\alpha=\log_2(1+3e),\beta=B/(B+Q),\theta=1-\alpha-\beta$.

- At zero error, $Z$ is integral and agrees with $Y$ modulo 2. Recompute with $B=0$ to get $\mathcal P_k(Z)\ge w$. Also $D^B e\sqrt N<1$ forces zero error. If $G=0$ one can use $\beta=0$ for arbitrary real or complex $Z,L$ and compare M3.
- In the complex plane for $D=2,\theta>0$, the geometric cost bound is $w-\mathcal P_2(Z)\le[(\alpha+\beta)\operatorname{diam}(S)\log_2D_Y+W(S)\log_2 3]/\theta$.
- In finite dimension $k\ge1$ take the supremum over real or complex ordinary systems. For $\theta>0$,
  $$\theta(w-\mathcal P_k(Z))\le\alpha K_L+\beta K_G+W(S)h_2(\theta,\alpha,\beta).$$
  Both $K_A=\max(0,\mathcal P_k(A)-w)$, with $K_0=0$, are bounded by the gathering excess $\chi=\min_o\sum_\nu\log_2d_\nu\sum_{x\in I_\nu}\|x-o\|-w$. Any center gives an upper bound. Try a common midpoint or weighted geometric median. For an upper bound on $e$, optimize the entropy on the interval or bound it by $\log_2 3$. For $\theta\le0$ try a cut, M3 or M4.
- With fixed geometry and tensor powers, $B_n/Q_n\to0$ and $e_n\to0$ give $o(n)$ loss. Recheck each normalized cost for changing geometry or format.

[`ATG thm:geometric-cost`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L234-L268) · [`ATG modular:thm:flat`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1279-L1281) · [`ATG modular:thm:modular-hyper`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2030-L2064)

## M3 Correlation

For nonzero $X$ of the same format with positive absolute Frobenius cosine $\gamma$ against $Y$, $\mathcal P_k(X)\ge w-W\log_2(\gamma^{-2})$. With pure relative norm error $e<1$, projection onto the span of $X$ gives $\gamma^2\ge1-e^2$. An unrestricted correction invalidates this inference for $X=Z$. Keeping $r$ of $d$ shared values gives $\gamma^2=r/d$ and equality. An averaged functional passing all correlation tests retains product additivity but need not retain direct-sum equality.

[`ATG modular:thm:hyperedge`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2381-L2389) · [`ATG modular:cor:averaged`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2420-L2428)

## M4 Amplification at fixed modulus

Assume $\chi=0,D=2,W>0,e<1$. Even if the direct test fails, put $V=Y-G=Z+L$, $Z_k=V^{\otimes k}-L^{\otimes k}$, $G_k=Y^{\otimes k}-V^{\otimes k}$. Denominator bits grow to at most $kB$, modulus bits remain $Q$, and relative error becomes $e^k$. Telescope $Z_k$ with one copy of $Z$ per summand and gather the remaining factors at cost $w$ each. Thus $\mathcal P(Z_k)\le(k-1)w+\mathcal P(Z)+W\log_2 k$.

When $t=Q/(kB+Q)>\alpha_k=\log_2(1+3e^k)$, M2 yields
$$(t-\alpha_k)(w-\mathcal P(Z)-W\log_2 k)\le W\log_2 3.$$
For bounded $B/Q$ and $e\le1-\eta$ along a subsequence, a sufficiently large fixed $k$ makes the margin uniformly positive. A linear price gap at fixed geometry then contradicts the bound. Taking $Z^{\otimes k}$ alone has the wrong residual. See [Feng, section 14.3b](https://arxiv.org/pdf/2612.21913v1#page=100) and [R4](atg-rank.md).

## M5 Very high precision and the denominator trap

Fix at least two terminals $S$ over the reals or complexes. For every ordinary spectral point $f$ on them define $t_f=\max_{P\subseteq S,\ |P|\ge2}\log_2 f(D_P(2))/W(P)$. Require $c_n\ge0$ and $\log_2 f(A_n)\le t_fc_n$ for **all** such points. A shared product qualifies at its price, restrictions preserve the bound and products add costs. A supremum on one Euclidean flat may require the transfer-probes lemma. Charge added wires on both sides.

Let $Y_n$ be a standard shared product with $O(n)$ total label bits. Sup error $2^{-\omega(n)}$ implies $c_n\ge w(Y_n)-o(n)$. If instead $Y_n=A_n+P_n+N_n$, fixed even $D$, $\lambda_n\to\infty$, entries of $P_n$ divisible by $D^{\lceil\lambda_n n\rceil}$, $\|N_n\|_\infty\le D^{-\lambda_n n}$ and $D^{h_n}N_n$ integral for integer $h_n\ge0$, retain the penalty:
$$c_n+W(S)\log_2(2+h_n)\ge w(Y_n)-o(n).$$

Test with $J=2^n,L=D^{n^2},Y_n=I_J$. The matrix $A_{ij}=L^{i-j}$ has rank one. Multiples of $L$ cancel the lower triangle and the upper error is at most $1/L$. Here $h_n=n^2(J-1)$ and its logarithm is linear in $n$. The bounded bit ratio in M4 also fails.

[`ATG modular:thm:diagonals`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1483-L1502) · [`ATG modular:lem:transfer-probes`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2074-L2084)
