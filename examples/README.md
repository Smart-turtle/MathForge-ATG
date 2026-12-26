# A construction that meets the lower bound

[中文推导](#多割构造) · [Executable input](two-branches.json) · [Rank card R3](../skills/mathforge/references/en/atg-rank.md)

Place two independent equality labels on $UVW$ and $VX$, with sizes 8 and 2. In coordinates,
$$Y_{a,(b,j),c,k}=[a=b=c][j=k].$$
All indices start at zero. Write $Z=A+B$ with real prefix ranks at most $(7,5,2)$ and $(2,13,2)$ respectively in order $UVWX$. Only $Z$ must be integral. Allow any entrywise correction $G\in6\mathbb Z$. How small can $\|Y-Z-G\|_F^2/\|Y\|_F^2$ be?

**Answer. The minimum is $7/16$.** The three cut ranks are $(8,16,2)$. Every separate width sum reaches its target. The joint lower bound on the squared error is $1-5/16-2/8=7/16$. Here is a direct proof of both directions, independent of the general joint bound.

## Lower bound

Define $M(T)_{(a,j),(c,k)}=\sum_b T_{a,(b,j),c,k}$. Then $M(Y)=I_{16}$. This merges rows at the middle cut, so $M(A)$ has rank at most 5. At the first cut $B$ has rank at most 2. Write it as $\sum_{t=1}^2 u_t(a)V_t(b,j,c,k)$. The columns of $M(B)$ lie in the span of the four vectors $u_t\otimes e_j$. Hence $M(Z)$ has rank at most 9.

Let $E=Y-Z-G$. Delete every nonzero row of $M(E)$ and the matching column. The corresponding principal submatrix of $M(Z)$ equals the identity modulo 6, so its integer determinant is nonzero. At least 7 rows were deleted. Each needs a distinct nonzero **original** integral error entry. Thus $\|E\|_F^2\ge7$ and $\|Y\|_F^2=16$. Summation over $b$ need not decrease the norm.

## Matching witness

Take $G=0$. Keep these unit entries of the target, listed by their independent labels $(a,j)$.

|Branch|Assignments|Actual prefix ranks|
|---|---|---|
|A|$(2,0),(2,1),(3,0),(3,1),(4,0)$|$(3,5,2)$|
|B|$(0,0),(0,1),(1,0),(1,1)$|$(2,4,2)$|

For these truncations the ranks count distinct $a$, retained pairs and distinct $j$ respectively. This follows by inspecting the disjoint supports of nonzero rows or columns. The two lists are disjoint, so exactly 7 of 16 unit entries are dropped.

From the repository root, run the checker in bash or PowerShell.

~~~sh
python skills/mathforge/scripts/atg.py realize '{"sites":["U","V","W","X"],"labels":[[["U","V","W"],8],[["V","X"],2]],"widths":[[7,5,2],[2,13,2]],"kept":[[[2,0],[2,1],[3,0],[3,1],[4,0]],[[0,0],[0,1],[1,0],[1,1]]]}'
~~~

For Windows PowerShell versions with legacy quoting use this equivalent pipeline.

~~~powershell
Get-Content -Raw examples/two-branches.json | python skills/mathforge/scripts/atg.py realize
~~~

The checker reconstructs sparse flattenings and performs rational elimination. It reports actual ranks and checks the budgets. It accepts disjoint unit-entry truncations. Other families of witnesses need their own verification. Attainability in a specified physical network can impose additional constraints.

## 多割构造

独立指标分别在 UVW 和 VX 上共享，维数为 8 和 2。沿 UVWX 顺序，两项的前缀秩上限分别为 $(7,5,2)$ 和 $(2,13,2)$。只要求总和 $Z$ 为整数，修正 $G$ 逐项为 6 的整倍数。最小相对平方误差为 $7/16$。

对上面的目标按 $b$ 求和得到 $I_{16}$。第一项在中间割合并行后秩至多 5。第二项在首割秩至多 2，故合并后列空间包含在两个首割向量分别与两个 $e_j$ 张量积所张成的空间中，秩至多 4。合计至多 9。删除求和后的有错行和对应列，剩余主子阵模 6 是单位阵，故至少删 7 行。每个这样的行至少需要一个不同的原始非零整数误差，平方误差至少为 7。此处没有假设求和使范数不增。

取 $G=0$，两项各保留表中从零开始编号的 $(a,j)$ 单位项。三个割的秩分别等于保留的不同 $a$ 数、二元组数、不同 $j$ 数，均满足预算。共保留 9 项，丢 7 项，目标平方范数为 16，达到下界。上面的命令可以逐割重算。
