# Rank tests for shared indices

Use a nonempty product $Y$ of standard equality tensors. Write $Y=Z+G+E$, where entrywise $hZ$ is integral, $G\in m\mathbb Z$, $h\ge1,m\ge2$ are integers and $\|E\|_F\le e\|Y\|_F$, $0\le e<1$. The lattice constraint applies to the sum $Z$. Use real or complex flattening ranks. For a dyadic problem pass $h=2^b,m=2^q$ to the rank tools.

## R1 Restrict to an identity block

Freeze all indices internal to either side of the cut. The resulting disjoint identity blocks of order $r$ cover every 1 in $Y$. Averaging gives a block $I=U+V+F$ with $\|F\|_F^2\le e^2r$, where $U,V$ come from $Z,G$. Write $R$ for the cut rank of $Z$.

1. Every nonzero row of $F$ costs at least $h^{-2}$. Delete those rows and matching columns. The remaining principal minor of $U$ is integral and has determinant 1 modulo $m$, even for composite $m$. This proves $R\ge r-\lfloor h^2e^2r\rfloor$. In particular zero error forces $R\ge r$.
2. Let $B=I-F$ have rank $t$. The kernel uses $r-t$ units of squared error, so $t\ge(1-e^2)r$. On the orthogonal complement the remaining squared error is at most $e^2t$. Hence $\|B\|_F\le(1+e)\sqrt t$. AM–GM on singular values bounds any nonzero $t$-minor by $(1+e)^t$. For $R<t$ expand it by rows of $U+V$. At most $R$ rows can come from $U$ in a nonzero term. Each term is a multiple of $m^{t-R}/h^R$. Thus
   $$R\ge r(1-e^2)\frac{\ln(m/(1+e))}{\ln(mh)}.$$
   This also holds if $R\ge t$. Round up and take the strongest lower bound. This derivation reserves the kernel error first. The cited manuscript uses the weaker factor $1+e/\sqrt{1-e^2}$ in place of $1+e$.
3. Drop $\lfloor e^2r\rfloor$ crossing assignments, preserving all internal indices and setting $G=0$. The one-cut optimum is at most $\lceil(1-e^2)r\rceil$, with equality for $h=1$ or when corrections are forbidden. Different cuts may need different truncations. When $e\ge1$ zero suffices. Arbitrary diagonal weights require a new analysis.

For $r=64,h=4,m=64,e=1/10$, deletion gives 54 and truncation 64. Report the interval. At zero error the optimum is 64.

[`ATG thm:robust-cut-rank`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L457-L473)

## R2 Exact optima and limits

For disjoint all-ones rectangles (disjoint rows and disjoint columns), with $h=1$, the minimum squared error at rank at most $R$ is the area outside the largest $R$ blocks. See [Nilsson, v2](https://certxiv.org/abs/certxiv:2612.00081v2).

For a direct proof, sort blocks by increasing row count $p_i$ and write $q_i$ for the column count. Sample one row and one column independently per block. Delete index $j$ if the sampled column has an error in any position $i\ge j$. The retained minor is upper triangular modulo $m$ with diagonal 1. At most $R$ blocks remain. The expected deleted area charged to each erroneous entry in block position $(i,j)$ is at most $p_jq_j/(p_iq_j)\le1$. Sum this bound, then use integrality. Keeping the largest blocks realizes the bound.

For $h=m=a\ge2$, the matrix with rows $(1,1/a),(a,1)$ has rank one. A correction of $-a$ at $(2,1)$ leaves squared error $1/a^2$ against $I_2$. Each finite $a$ still forbids zero error.

[Gao, Theorems 1–2](https://arxiv.org/pdf/2612.36054v1#page=5) studies fixed shape and rank budget as $h,m$ both diverge. For $s>R$, $s$-minors lie on a grid of step $\delta_s=m^{s-R}/h^R$. When $\delta_s^{1/s}$ tends to zero and the next step diverges (or $s$ is maximal), the limiting set is rank at most $s$. A positive finite limit $\lambda$ additionally imposes the grid $\lambda^s\mathbb Z$ on $s$-minors. Continuity gives necessity. Check the approximation construction for sufficiency before using this limit.

## R3 One branch across all prefix cuts

Choose one order of at least two sites for every branch. Let $r_i$ be the product of dimensions of labels straddling prefix $i$ and $w_{\ell i}$ a cut-rank upper bound for branch $\ell$ of $Z=\sum_\ell Z_\ell$. By [the layered automata argument, Theorem 2 and Lemma 3](https://hexagonmath.org/pdf/2612.04945v1#page=4),
$$\sum_\ell\min_i(w_{\ell i}/r_i)\ \ge\ \gamma.$$
Use $\gamma=1$ for $e=0$, $1-e^2$ for $h=1$, and otherwise $(1-e^2)\ln(m/(1+e))/\ln(mh)$. Consequently one of the $K$ branches reaches $\gamma r_i/K$ at **every** cut.

To see the mechanism, choose a common multiple $D$ of the cut ranks. Tensor every term with extra adjacent wires of dimension $D/r_i$. All target ranks now equal $D$. At internal site $j$ the ending and starting label tuples have equal cardinality $b_j$. Restrict to the graph of a uniform bijection, fixing singleton labels uniformly (product of dimensions $S$). Contract with independent random signs on surviving full local coordinates at each internal site. The target is a signed permutation of order $D$. A coordinate survives with probability $1/(S\prod b_j)$. The signs cancel cross terms in expected squared error, and the enlarged target norm squared was $DS\prod b_j$. Some choice costs at most $e^2D$. The lattice survives. Apply R1 and rank subadditivity after bounding each contracted branch by $D\min_i(w_{\ell i}/r_i)$.

Example. A six-valued label spans ABCD. The branches use a five-valued label on ABC and on BCD respectively. In order ABCD the profiles are $(5,5,1)$ and $(1,5,5)$. Every separate cut has enough combined width, but $1/6+1/6<1$ rules out equality. Try other common orders when the first fails to certify anything.

For a sharp example take $Y_{a,(b,j),c,k}=[a=b=c][j=k]$ with six values of $a$ and three of $j$. Width budgets $(5,4,3),(1,14,3)$ give $4/18+1/6=7/18$ against $(6,18,3)$. For $h=1$ the error squared is at least $11/18$ in relative units. Keep $(a,j)=(2,1),(2,2),(2,3),(3,1)$ in the first branch and all $a=1$ in the second. Their profiles $(2,4,3),(1,3,3)$ fit and exactly 11 unit entries are lost. This construction concerns rank budgets alone.

## R4 Two allowed pairings

[Feng, Theorem 14.3](https://arxiv.org/pdf/2612.21913v1#page=97) considers $d=2^n$, target $\delta_{ik}\delta_{jl}$, and only the pairings $ij|kl$ and $il|jk$. Take width exponents $\rho,\sigma\ge0$ up to $o(n)$ in log base two, a dyadic lattice on the sum, and bounded $b/q$. For $\rho^2+\sigma^2<4$ the optimal relative error tends to 1.

Choose $c^2+s^2=1$ with $c>\rho/2,s>\sigma/2$. Place the sites at $(c,s),(c,-s),(-c,-s),(-c,s)$. The diagonals cost $4n$ and gathering at the origin costs the same. Two auxiliary points $(\pm x,0)$ give the first group an upper bound $4n\sqrt{(c-x)^2+s^2}+2x\log_2 m$ for width $m$. Its right derivative at zero has negative linear leading term. Use the vertical axis for the second group. Summing costs only $2(c+s)$ extra. A linear gap contradicts [M4](atg-geometry.md) on any subsequence with error bounded away from 1. Equality of the exponents' squared sum to 4 loses strictness. Allowing the target pairing defeats the obstruction.
