# Contributing to MathForge

The most useful contributions are small reproducible failures, missing hypotheses, proof repairs and independently checked examples.

1. State the claim exactly, including the field, normalization, lattice, error model and quantifiers where relevant.
2. Give a minimal input, expected result and derivation. If a citation is involved include the version, theorem label and a direct link. For a proposed counterexample check every premise.
3. Keep English and Chinese notes aligned. For a new card include its scope, worked check, failure case and paper-qualified sources. If the upstream version changes, regenerate and audit the entire index as described in [the index guide](tools/README.md).
4. Add regression coverage. Use only original contributions you can share under MIT. Link third-party papers directly and keep manuscripts, caches, private work and credentials out of the tree.

~~~sh
python -B -m unittest discover -s tests
python -B benchmark/run.py check
node tests/browser_math.cjs
~~~

For website changes run `python tests/site_smoke.py` with Playwright and Chromium installed. For Lean changes check the [pinned project](README.md#lean-4). Report exactly which commands ran. For dataset changes see [the benchmark protocol](benchmark/README.md).

欢迎用中文提交反例、勘误和可复现的测试。请附上原命题、最小样例、预期结果、推导或文献版本，并注明哪些步骤已实际核验。
