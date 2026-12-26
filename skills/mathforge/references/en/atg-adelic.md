# Adelic comparisons and simultaneous choices

Use natural logarithms in A1–A5 and bits in A6. These are routes into specific preprints. Keep $H$ and the local functionals within the same existence theorem.

## A1 Decide what must be simultaneous

|Need|Input|Scope and check|
|---|---|---|
|Archimedean operations, continuity or Hodge transport|AC|One $H$ over a totally imaginary field. At each scale, translation-invariant probability laws at the places work for all nonzero tensors. Check descent after extending to $K(i)$. Cross-scale coupling needs more.|
|A separate optimum at each finite place for each tensor|ERH|On a number field at fixed scale use a supremum $B_v$ of admissible functionals for a global $H$ on the algebraic closure. Attainment and common near-optimizers do not follow.|
|Multiple tensors, extensions and scales under one choice|SAC|One law on $(v,P_1)$ per prime works on its support simultaneously. Keep expectations distinct from sample values. Archimedean random functionals need a separate input.|
|Products of stars, dense local subfields, common means|ELL|Fix the field, local embeddings, integer $t\ge1$ and scale $1/t$. A normalized positive linear mean need not be countably additive. General sums cost $O_S(\ln m)$. Check for a common apartment before using the exact direct-sum rule.|
|Polynomial parameters or Newton truncation|SAC|Use the Gauss extension and placewise deformation budgets in A4.|
|One close embedding and savings elsewhere|ATG|To exclude a sequence check all growth and precision hypotheses in A6.|

If feasible pairs are $(0,1),(1,0)$, the coordinatewise supremum $(1,1)$ is unattainable. Use a common law for samplewise claims. Finite union bounds still work for a positive mean. Infinite probability-limit arguments require extra justification.

[`AC thm:Aprices`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L386-L414) · [`ERH r:input`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L2361-L2381) · [`SAC thm:A3`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L215-L239) · [`ELL ares:3.2`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L9633-L9677) · [`ELL ares:3.11`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L13200-L13209) · [`SAC prop:A4`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1087-L1109) · [`SAC thm:A5`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1402-L1414) · [`ATG thm:archimedean-transfer`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5931-L5956) · [`ATG thm:A3`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6207-L6240)

## A2 Units, operations and diagonal matrices

Normalize $n_v=[K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]$, $|p|_v=p^{-1}$ over $p$. Weights over each base place sum to one. Count conjugate pairs with local degrees or average over embeddings. Use the Euclidean coefficient norm $F_v$ at infinity and the maximum norm elsewhere. The product formula gives $h(cT)=h(T)$ for $h(T)=\sum n_v\ln F_v(T)$ and $c\ne0$. Reduce rational entries to a primitive integral vector $a$ to get $\frac12\ln\sum a_i^2$. The archimedean-only $h_\infty$ need not be scale invariant. A6 uses a different size.

For AC, $H$ uses natural units, $P_v(c)=\lambda\ln|c|_v$. Local prices add on products and contract under a one-site map of norm at most one, even with spectator legs. Moving a $d$-leg costs at most distance times $\ln d$. Direct sums combine via $\mathrm{soft}_a(z)=a\ln\sum_i\exp(z_i/a)$ with maximum at $a=0$. Use $a=W(S)$ globally and at finite places, $a=W(S)+\lambda/2$ for archimedean $P_v$. To inherit the increment bound $b+\lambda\ln\|L\|_v$ for a general map, first prove the global bound $b$ on every nonzero input with all spectator extensions.

At distance $a>0$ a diagonal with $d$ nonzero entries has $H=a\ln d$ and $P_v=\mathrm{soft}_{a_v}(\lambda\ln|t_i|_v)$. Over $\mathbb Q(i)$ with $a=\lambda=1$, diagonal $(1,3)$ gives $\ln(4/3)$ at 3, $\ln2$ elsewhere finite, $\tfrac32\ln(1+3^{2/3})$ at infinity and height $\tfrac12\ln10$. Invertible changes suffice globally. Require contractions in both directions for local invariance. Use unitary SVD at infinity and valuation-ring Smith operations with denominator scaling at finite places.

[`AC thm:Aprices`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L386-L414)

## A3 Turn a budget into existence or contradiction

AC gives $P_v(T)\le H(T)+\lambda\ln F_v(T)$ and $\sum n_v(\mathbb E P_v-H)\ge0$. Subtract to obtain $\Delta_v=H+\lambda\ln F_v-P_v\ge0$ with $\sum n_v\mathbb E\Delta_v\le\lambda h(T)$. For thresholds $\tau_i>0$, bad places with some expected loss at least $\tau_i$ have mass at most $\sum_i\lambda_i h(T_i)/\tau_i$. A candidate set of **strictly larger** mass contains a place passing every test in expectation. For a single realization, redo the union bound on a common sample space.

ERH uses $\sum_{v\nmid\infty}n_v(B_v-H)+\lambda h_\infty\ge0$. Each admissible candidate in the supremum must satisfy local domination on all nonzero tensors. In SAC the marginal of the sampled place on $K$ gives the weights $n_w$ and one sample defines $P_\lambda(T;x)=\lambda P_1(T;x/\lambda)$. Integral nonzero $T$ has $P_\lambda\le H$ throughout the support and $\sum_p\mathbb E_{\lambda,p}(H-P_\lambda)\le\lambda h_\infty$. Do not weight the marginal twice. For nonintegral entries use conditional local domination and $\sum_{\rm fin}n_v\mathbb E_v(H-P)\le\lambda h_\infty(T)$. At 3, $T=1/3$ has $H-P=-\lambda\ln3$. Clear denominators or use $\Delta_v$. Include every nonintegral place in the finite-set ELL variant.

AC bridge refinement. Move two designated groups of legs, each of product dimension $d$, left and right by $g>0$ to form $T'$. Put $m=H(T)+2g\ln d-H(T')\ge0$ and let $\Sigma$ contain the infinite and dyadic places as prescribed. Then
$$\sum_{v\in\Sigma}n_v(\mathbb E P_v-H)+\lambda\sum_{v\notin\Sigma}n_v\ln F_v
\ge\tfrac{\lambda}2\ln d-2m-g\log_2 d\,\ln\cosh(\lambda\ln2/g).$$
The magnitude of the last cost is at most $(\ln2)\lambda^2\ln d/(2g)$. The movement slack $m$ must also be controlled.

[`ERH r:input`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L2361-L2381) · [`SAC thm:A3`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L215-L239) · [`SAC eq:A-local-dom`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1242-L1260) · [`SAC eq:A-global-dom`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1246-L1264) · [`AC prop:Abridge`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L1920-L1941)

## A4 Gauss extension and Newton truncation

For a nonzero polynomial tensor of total degree at most $D$ in $d$ variables,
$$f_n=\tfrac1n\max_e\{\Pi([X^e]T^{\otimes n})-t\cdot e\},\qquad
|\Pi_t(T)-f_n|\le\tfrac{W(S)}n\ln\binom{nD+d}d.$$
Give zero coefficients value $-\infty$. Check the error again if $d,D$ vary. A monomial $X^\gamma T_0$ yields exactly $\Pi(T_0)-t\cdot\gamma$.

For integral polynomial coefficients put $C=H_t(T)$ and include all archimedean places in a finite set $B$. At each $v\in B$ choose $S(X,U)$ with $S(X,d)=T(X)$. State $i$ leaves a prefix of $U$ free, substitutes $d$ elsewhere, has mass $m_i\ge0$ and increment $w_i$ vanishing in substituted coordinates. Extend $t$ by zero, put $C_i=H_{t+w_i}(S_i)$.

1. Require $\rho\ge(0,\ln|d|_v)+\lambda^{-1}\sum_i m_i w_i$ coordinatewise. At infinity bound the norm by $e^M$ on the product circles of radii $e^\rho$. At finite places bound each coefficient by $\exp(M-\rho\cdot e)$.
2. With $G_v=\lambda M+\sum_i m_i(C_i-C)$ the total $\sum_{v\notin B}n_v\mathbb E_v[C-P_t(T)]$ is at most $\sum_{v\in B}n_vG_v$.
3. Without deformation, norm at most $e^M$ on each unit torus gives budget $\lambda M$. For $A+XB$ with both norms at most 1 use $\lambda\ln2$. Orthogonality at each embedding halves this cost.

[`SAC prop:A4`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1087-L1109) · [`SAC def:budget`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1321-L1361) · [`SAC thm:A5`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1402-L1414)

## A5 Uniform parameters

Divide each loss by the intended main term. Under tensor powers $H,P,h$ and the same-sample $\Delta$ all scale linearly. Keep $W_n\ln m_n$ for ordinary summation and account for operator norms. With main term $cn$, $W_n=\sqrt n$ and $m_n=\lceil e^{\sqrt n}\rceil$, the sum cost is itself order $n$. Recompute the union budget as the test count grows. Report the exact missing input when strict slack, nonnegativity or common choices fail.

## A6 Polynomial certificates and transfer in bits

Let $J\to\infty$, $P$ superpolynomial with polynomial $\log P$, and $X$ a nonempty shared product on its support union $S$, $1\le W(S)\le3$, $\log D_X\le\mathrm{poly}(J)$, $w=w(X)$. Bound the log field degree and log root discriminant polynomially. Size uses the archimedean maximum of $\log^+$ plus weighted finite $\log^+$ contributions, with joint denominators. A certificate $\Phi(z)=V$ uses an integral polynomial tensor with price supremum at most $u$ for **all complex evaluations**. Total degree and each log of one plus coefficient 1-norm are polynomially bounded, and parameter $\log^+$ is at most $2^{\mathrm{poly}}$. Local network map entries may be parameters.

Both routes need $1/\mathrm{poly}\le g=o(1)$ and absolute Frobenius distance from $X$ at the special embedding at most $2^{-P^{1/5}}$. Reopen the definitions and verify uniformity before using either exclusion.

- Archimedean transfer. Size at most $H$, $P\le H\le2^{\mathrm{poly}}$, a $w+1$ certificate at every embedding. Other archimedean places of total weight $\rho>0$ admit $Q$-bit approximations with $w-g$ certificates, $Q\le2^{\mathrm{poly}}$ and $\rho Q\ge H/g^4$. Such a sequence is excluded. The modular variant has different hypotheses.
- Finite-place transfer. Check the fixed parameter space. Require $P\le H\le P\,\mathrm{poly}$, $Q/P$ superpolynomial, $\log Q\le\mathrm{poly}$, size at most $H$. Above a fixed base place use mass at least $1/\mathrm{poly}$ with $h_v(T)\le H$, compatible $Q$-bit polynomial approximation, original coordinate degree at most $P$ and joint coefficient size at most $Q\,\mathrm{poly}$. For each arbitrarily large fixed $C$, eventually at every such place and complex embedding, every branch on a base subset of polydisc measure at least half needs $QJ^C$-bit approximation at certificate cost $w-g$. The polynomials, $g$ and certificate bounds must be independent of $C$.
- For collinear sites check line transfer. For savings from two-stage networks check all format, group size, load, norm and relative-rank hypotheses before invoking the readout lemma.

[`ATG sub:A1`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5588-L5606) · [`ATG def:A-certificate`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5693-L5706) · [`ATG sec:multiplier`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5820-L5838) · [`ATG thm:archimedean-transfer`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5931-L5956) · [`ATG thm:A3`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6207-L6240) · [`ATG cor:line-transfer`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6425-L6433) · [`ATG lem:B1`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6558-L6580)
