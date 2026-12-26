<div align="center">
  <img src="docs/mark.svg" width="62" alt="">
  <h1>MathForge ATG</h1>
  <p><strong>An AI math research toolkit for proof review, counterexamples and arithmetic tensor geometry.</strong></p>
  <p><a href="https://smart-turtle.github.io/MathForge-ATG/"><strong>Open the interactive lab →</strong></a> &nbsp; · &nbsp; <a href="README.zh-CN.md">简体中文</a> &nbsp; · &nbsp; <a href="benchmark/">24 challenges</a> &nbsp; · &nbsp; <a href="https://github.com/Smart-turtle/MathForge-ATG/releases/latest">Download</a></p>
</div>

Can two branches of a tensor network pass **every single cut** and still fail together? Change the order in the [live demo](https://smart-turtle.github.io/MathForge-ATG/?lab=cuts&lang=en), then copy the problem into your AI agent or replay the calculation in Python.

~~~sh
npx skills add Smart-turtle/MathForge-ATG --skill mathforge
~~~

[![Interactive tensor diagram with two branches. All seven cut tests pass, but the joint ratio is only one third.](docs/preview.png)](https://smart-turtle.github.io/MathForge-ATG/?lab=cuts&lang=en)

## Quick start

**In the browser** · Try [joint cuts](https://smart-turtle.github.io/MathForge-ATG/?lab=cuts&lang=en), [drag a shared index](https://smart-turtle.github.io/MathForge-ATG/?lab=geometry&lang=en), or [change the error budget](https://smart-turtle.github.io/MathForge-ATG/?lab=rank&lang=en). The diagrams and quiz run locally in JavaScript. No account, model API or build step is needed. Each lab can copy an answer-free problem, a shareable link and a Python input.

**With an AI agent** · Run the command above in your project with Node.js and npx. Select your agent in the installer. For a project-local Codex installation with a copy of the files, use

~~~sh
npx skills add Smart-turtle/MathForge-ATG --skill mathforge -a codex --copy
~~~

Alternatively, extract the [skill ZIP](https://github.com/Smart-turtle/MathForge-ATG/releases/latest/download/mathforge-skill.zip) into `.agents/skills/` or place the [mathforge directory](skills/mathforge/) in your agent's skill folder. The result should include `mathforge/SKILL.md`, `scripts/` and `references/`. For Claude Code use `.claude/skills/`. Start a fresh session, then try

> Use $mathforge to audit this claim. Each branch may choose its own cheapest cut, so passing all individual rank tests guarantees a simultaneous tensor network realization. Find the first gap and give a checkable counterexample.

For general math, try *“Review my proof. Find the first unsupported implication. Either repair it or give the smallest counterexample you can verify.”* The skill routes ordinary questions to direct arguments and uses ATG when the structure fits. It supplies instructions, references and tools to an existing agent. The model and execution environment come from your host.

**With Python only** · Clone the repo and use Python 3.10+ from the root. No pip dependencies for the calculators, benchmark or core tests.

~~~sh
git clone https://github.com/Smart-turtle/MathForge-ATG.git
cd MathForge-ATG
python skills/mathforge/scripts/atg_source.py --card R1 R3 --json
~~~

## Why seven passing tests can fail together

A label with six values spans sites A, B, C and D. Two branches can share labels of size five on ABC and BCD respectively. Each separate cut has total rank capacity at least six. In order ABCD the upper bounds are

|Branch|A vs BCD|AB vs CD|ABC vs D|Smallest ratio|
|---|---:|---:|---:|---:|
|ABC|5|5|1|1/6|
|BCD|1|5|5|1/6|
|Target|6|6|6|1|

Contract B and C against all-ones vectors. The target becomes $I_6$. The first branch has rank at most one across the last cut, the second at most one across the first. Their contracted sum has rank at most two. Even allowing arbitrary multiples of six as an exact correction leaves a principal determinant congruent to one modulo six. So the proposed representation is impossible.

Try the less revealing order BADC as input. The search finds an order with no failed prefix taken alone and a joint ratio of $1/3<1$. This pipeline works in PowerShell and bash.

~~~sh
'{"sites":["B","A","D","C"],"labels":[[["A","B","C","D"],6]],"branches":[[[["A","B","C"],5]],[[["B","C","D"],5]]]}' | python skills/mathforge/scripts/atg.py search
~~~

For a matching construction, see [the exact 7/16 example](examples/). The `realize` command rebuilds sparse flattenings, checks each prefix rank and verifies the squared error. The example gives a separate proof of optimality.

## What's included

|Task|Starting point|
|---|---|
|Solve a problem, challenge a proof or check a Lean statement|[Agent instructions](skills/mathforge/SKILL.md) and [research procedures](skills/mathforge/references/research.md)|
|Choose an ATG method|26 bilingual cards on [rank](skills/mathforge/references/en/atg-rank.md), [geometry and modular comparison](skills/mathforge/references/en/atg-geometry.md), [adelic budgets](skills/mathforge/references/en/atg-adelic.md) and [applications](skills/mathforge/references/en/atg-applications.md)|
|Check a calculation|[11 commands with runnable inputs](skills/mathforge/references/atg-use.md) using fractions, exact rank and interval enclosures|
|Trace a theorem|[Offline index](skills/mathforge/references/atg-sources.json) with 7,324 label occurrences in a pinned source collection, including 101 distinct paper-qualified references used by the cards|
|Evaluate an agent|[24 bilingual questions](benchmark/), separate answer key, prompt export, JSONL scoring and a human proof rubric|
|Verify finite lemmas|[Lean 4 file](skills/mathforge/scripts/ATGCut.lean) with four axiom reports|

## Reproduce the checks

~~~sh
python -B -m unittest discover -s tests
python -B benchmark/run.py check
node tests/browser_math.cjs
~~~

The Node test enumerates 46,080 joint-cut settings and 37,248 rank settings and compares 425 cases with Python. The optional [browser smoke test](tests/site_smoke.py) needs Playwright and Chromium. Open `docs/index.html` locally to use the full demo offline.

For prompt-only export and grading, see the [benchmark protocol](benchmark/README.md). The questions are public, and some are close variants of worked examples. Letter accuracy and proof quality are scored separately. No agent performance improvement is claimed.

### Lean 4

The project pins Lean and Mathlib v4.34.1. With Elan installed, use the repository root and allow space for Mathlib.

~~~sh
lake exe cache get Mathlib.LinearAlgebra.Matrix.Rank Mathlib.Data.ZMod.Basic
lake env lean skills/mathforge/scripts/ATGCut.lean
~~~

The four declarations cover congruence rank, an error-row inequality, a shared-cut estimate and finite weighted selection. Each reports only `propext`, `Classical.choice` and `Quot.sound`. The network reduction, the joint inequality and the rest of the research notes have separate mathematical arguments outside this Lean file.

## Sources and limits

The [source guide](skills/mathforge/references/atg-use.md) uses [openai/math at 25d68c0](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2), checked on 2026-12-26, and links independent work. Full manuscripts stay upstream. An optional `--fetch` retrieves a requested file and verifies its digest. For current research recheck revisions, corrections and dependencies. Locator checks establish where text occurs. They cannot certify a preprint or a disputed theorem.

[Share card](docs/social.png) · [Contribute a counterexample or correction](CONTRIBUTING.md) · [MIT for original content](LICENSE) · [Sources and attribution](skills/mathforge/NOTICE.md)
