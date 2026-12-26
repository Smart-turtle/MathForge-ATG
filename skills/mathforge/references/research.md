# General math research procedures · 数学研究流程

Use only the relevant procedure. Keep working notes concise. Return a checkable argument in the language of the request.

## Solve or refute

- Write a positive theorem and its logical negation. Track the order of choices, especially uniform constants, sample points and limits. Check whether a single witness must serve all tests.
- Separate necessary from sufficient conditions. For a proposed optimum, keep a lower-bound proof and a construction in the same model. For equality, inspect where every inequality can be tight.
- Try reductions that preserve the problem. Justify changing basis, clearing denominators, taking closure or imposing symmetry. Restore cases lost by division, genericity or normalization.
- For existence use a direct construction, induction, a compact limit with closed constraints, or an explicit common probability space with positive success probability. Verify that the resulting object meets each original hypothesis.

## Audit a proof

Reconstruct its dependency graph starting at the conclusion. Locate the earliest invalid implication and name the missing hypothesis. Check the downstream effect before suggesting a repair.

|Potential gap|Quick check|Repair to attempt|
|---|---|---|
|The optimizer may depend on the test|Take feasible pairs $(1,0),(0,1)$|Seek a common choice or optimize the sum|
|Every term is small but the number grows|Sum $n$ copies of $1/n$|Bound the total uniformly|
|Equality after taking a limit|Approximate an excluded endpoint in an open set|Prove closedness or give a finite witness|
|Sampling improves an average|Two bad events cover the whole space|Use strict total slack and a common law|
|Rounding at an integer threshold|Compute both interval endpoints|Use exact arithmetic or an explicit residual bound|

A broken argument can have a true conclusion. Explain separately whether the statement was proved, refuted, or remains open. To test an attempted repair rerun the original counterexample.

## Find a counterexample

Start with small exact structures. Generate only cases satisfying the premises, including all distinctness, coprimality or positivity requirements. Record any symmetry reductions and the size bound. Minimize a candidate by removing coordinates, lowering coefficients and dividing common factors only where admissible. Recompute each premise and the failed conclusion directly from definitions. Floating-point output near a boundary needs an exact witness or certified intervals. An exhaustive bounded search settles only the stated finite range unless a reduction covers larger cases.

Example. The proposed rule “two symmetric matrices with positive eigenvalues have a symmetric product” fails for $A=\mathrm{diag}(2,1)$ and $B$ with rows $(2,1),(1,2)$. Their eigenvalues are $(2,1)$ and $(3,1)$, yet the off-diagonal entries of $AB$ are 2 and 1. The precise missing condition is commutation, since $(AB)^T=BA$.

## Check a source

For a novel or disputed claim, consult the latest primary statement, the version actually used, corrections and independent evidence. Match each variable, domain and exception to the current task. Keep an explicit dependency if a proof cannot be checked. Label a rederivation, a new extension, a repository status report and an actual local compilation separately. Cite a theorem number or stable location. Avoid circular use of a restatement of the target.

## Lean 4

Inspect the existing project and toolchain. Preserve the original declaration, imports, quantifiers and universe levels. Prefer small lemmas for the actual missing implication. Check the compiled proposition with `#check` or `#print` and use `#print axioms` on each final declaration. Inspect `sorry`, `admit`, added axioms and weakening of hypotheses, including indirect imports. Run `lake env lean path/to/File.lean` in the owning Mathlib project. Report build result, versions, axioms and any difference between the formal and informal statements. If a compiler is unavailable, label the proposed code untested.

## 中文速查

先写结论的否定式，特别检查量词次序、统一参数、共同样本和极限。审证明时给出第一处缺失的推理，并判断能否保留原结论。找反例时逐个核对全部前提，把候选缩小后用原定义重新计算。极值题需同一模型下的界与构造相遇。有限实验写清搜索范围。Lean 以原声明、实际编译结果和公理为准。引用研究论文时写明版本、所用定理及未解除的条件。
