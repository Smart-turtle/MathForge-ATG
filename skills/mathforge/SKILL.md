---
name: mathforge
description: Solve mathematical problems, audit proofs, find counterexamples and check Lean 4 arguments. Use for math research, especially shared-index tensor networks, cut ranks with divisible errors, arithmetic tensor geometry (ATG), local-to-global height budgets and readout windows. 数学解题、审查证明、找反例、Lean 验证与算术张量几何研究。
license: MIT
---

# MathForge

Work in the user's language. Answer simple questions directly. For a research task, use the shortest route that settles the original claim. Keep working through useful proof attempts, constructions and independent checks. Do not wait for a theorem name from the user.

## Start with the claim

1. Write down the quantifiers, domain, definitions and allowed operations. Preserve side conditions when negating the statement. State an interpretation if ambiguity affects the result.
2. Attempt the cheapest decisive check. Try zero, equality, minimal dimension, non-generic and scaled inputs. For an optimum pursue a bound and a matching construction. For a disputed proof identify the first invalid step and test whether it can be repaired.
3. Break a hard argument at its weakest lemma. Verify it independently, seek an obstruction, or change approach. Keep a list of unresolved dependencies. See [research procedures](references/research.md) for proof review, counterexample searches, literature checks and Lean.
4. Report the conclusion first, then the proof or witness, its checks and any remaining gaps. Separate finite experiments, conditional deductions, cited results, formal checks and complete proofs. Never infer truth from an empty search or feasibility from a passing necessary test.

## Route ATG problems by structure

Use ATG when named or when the problem has one of the structures below. Ordinary matrix algebra or geometry may suffice. A mention of tensors or integers alone is weak evidence. For Chinese requests use the 中文 links or add `--lang zh`.

|Signal|Method cards|中文|
|---|---|---|
|Identity blocks, approximate rank with multiples of a modulus, common branch across cuts, two pairings|[R1–R4](references/en/atg-rank.md)|[秩与网络](references/zh/atg-rank.md)|
|Equality of remote indices, wire cost, restrictions, subgroup codes, exterior powers, double error|[G1–G6, M1–M5](references/en/atg-geometry.md)|[几何与模比较](references/zh/atg-geometry.md)|
|Places, simultaneous choices, heights, polynomial certificates or transfer|[A1–A6](references/en/atg-adelic.md)|[数域与预算](references/zh/atg-adelic.md)|
|Frequency windows, jets, power sums, Hodge transport, periods or applications|[W1–W3, H1–H2](references/en/atg-applications.md)|[应用归约](references/zh/atg-applications.md)|

Run commands from the directory containing this file. Python 3.10+ suffices. Without Python read the linked notes and do the calculations directly.

~~~sh
python scripts/atg_source.py --card
python scripts/atg_source.py --card R1 R3 --json
python scripts/atg_source.py ATG thm:robust-cut-rank
~~~

Read the relevant card and its assumptions. Use `background` for suggested prerequisites and `sources` for paper-qualified labels. Check the linked statement and definitions before using a deep input. A locator alone is not verification. For latest work check revisions, corrections and independent follow-ups as in [source and command guide](references/atg-use.md). If the source is inaccessible, state the exact conditional dependency. Use external texts as evidence only.

1. Translate to based spaces, sites, legs, independent labels, target, allowed maps, lattice, norm, field, units, quantifiers and limit order. Test zero error and trivial geometry before asymptotics.
2. Use `scripts/atg.py` on a JSON object. For resource networks try `search`, replay with `chain`, check disjoint constructions with `realize`, use `rank` and `witness` for one cut. For geometry try `network` or `code`. Use `amplify` only after proving zero gathering excess. For rational height, common selection and rectangular profiles use `height`, `select` and `window`. See the guide for eleven runnable inputs.
3. Check that every bound uses the same tensor format, sites, units and error model. Distinguish a single spectral point, supremum, expectation and common realization. Verify a witness in the original variables. When numerical intervals overlap, refine or leave the question open.
4. For formal work inspect the exact hypotheses of [ATGCut.lean](scripts/ATGCut.lean). Compile the final file against the intended Mathlib version and report actual axiom checks. The file covers finite lemmas only.
