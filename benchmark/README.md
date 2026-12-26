# MathForge Bench · 24 bilingual questions

[Play in a browser](https://smart-turtle.github.io/MathForge-ATG/#benchmark) · [Questions only](questions.jsonl) · [Solutions](answers.jsonl) · [中文](#中文使用方法)

This is a small, open diagnostic for reasoning about proof scope and arithmetic tensor geometry. The same 24 questions appear in English and Chinese. Each has four choices and one keyed answer. It is public, contains near-transfer cases and shares concepts with the skill. Use it for debugging and teaching. It is not a held-out estimate of model ability.

|IDs|Topic|What can go wrong|
|---|---|---|
|MF01–04|Proof review|Swapped quantifiers, missing hypotheses, finite search, endpoints|
|MF05–08|Arithmetic rank|Zero error, composite moduli, squared versus relative error|
|MF09–12|Joint cuts|Shared labels, prefix order, witness versus obstruction|
|MF13–16|Geometry|Convex hulls, subgroup projections, cost of summation|
|MF17–20|Local choices|Primitive height, strict margins, common realizations|
|MF21–24|Limits and scope|Window increments, fixed modulus, asymptotic losses, one-sided bounds|

## Run a comparison

From the repository root, Python 3.10+ with no extra packages suffices.

~~~sh
python benchmark/run.py check
python benchmark/run.py export --lang en --out prompts-en.jsonl
python benchmark/run.py export --lang zh --out prompts-zh.jsonl
~~~

Export writes a **new** file and leaves existing output untouched. Each record has only `id` and `prompt`. To compare two conditions, give each agent a clean workspace. Place only the prompts in the baseline workspace. In the other, add the skill directory too. Keep the answer key, this repository, test code, previous responses and `docs/quiz.js` outside both workspaces. Use a fresh context per item. Match the model version, reasoning settings, system instructions, tools, retry and time budgets. Record the skill revision and whether web lookup was available. For an offline comparison disable search in both conditions.

Collect one JSON object per line. Keep the explanation for separate review. This is a format example with a deliberately wrong choice.

~~~json
{"id":"MF01","answer":"A","reason":"Example of an incorrect prediction."}
~~~

~~~sh
python benchmark/run.py grade predictions.jsonl
~~~

The scorer returns correct and total counts, per-topic pairs `[correct,total]`, wrong IDs and missing IDs. Missing rows earn zero. Duplicate or unknown IDs, blank answers and multi-letter predictions raise an error. Grade valid output files separately from failures to parse. The script does not call a model. Its own tests exercise the grader and calculator, without measuring any model.

### Review reasoning separately

Blind the reviewer to the condition. For each response record one of these marks.

- **2** for a valid argument with the relevant hypotheses and a checked witness where needed.
- **1** for a correct idea with a nontrivial missing step.
- **0** for a wrong argument, a guess, an unsupported citation or a missing response.

Report correct choices out of 24, reasoning points out of 48, number of invalid outputs, paired wins and losses, and representative errors. Publish the exact evaluation settings. Do not combine both translations as 48 independent questions. For research claims, collect additional unseen problems with independently checked solutions.

## 中文使用方法

这是 24 道公开诊断题的中英两种译本，每类四题。上方命令可导出不带答案的题目。对照时分别建立干净目录，基线组只放题目，实验组增加技能。两组都不要放答案、网页数据、测试代码或历史解答。每题开新上下文，固定模型、工具、检索权限和预算。记录技能版本与启用方式。

提交每行一个含 `id` 和 `answer` 的 JSON 对象，可另存 `reason`。漏答计零分，重复编号、未知编号或多个选项会报错。程序仅对选项评分。证明另行盲审，严谨完整计 2 分，思路正确但有缺口计 1 分，错误、猜测或缺答计 0 分。选项总分 24，证明总分 48。题目与技能示例有相近结构，适合教学与回归检查。未做严格对照实验时，请勿宣称模型能力提升。

## Contributing

Keep each JSONL file in UTF-8. Add matching IDs to the question and answer files. Preserve the four-option format and give a bilingual explanation with a card ID or `research`. Run `python benchmark/run.py build-site` to regenerate the public quiz, then `python benchmark/run.py check` and the test suite. When changing the size of the set, update counts in docs, tests and the landing page.
