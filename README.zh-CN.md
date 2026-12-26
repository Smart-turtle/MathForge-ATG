<div align="center">
  <img src="docs/mark.svg" width="62" alt="">
  <h1>MathForge ATG</h1>
  <p><strong>给 AI 数学助手用的研究工具箱，支持证明审查、反例搜索和算术张量几何。</strong></p>
  <p><a href="https://smart-turtle.github.io/MathForge-ATG/?lang=zh"><strong>打开中文交互实验 →</strong></a> &nbsp; · &nbsp; <a href="README.md">English</a> &nbsp; · &nbsp; <a href="benchmark/">24 道测试题</a> &nbsp; · &nbsp; <a href="https://github.com/Smart-turtle/MathForge-ATG/releases/latest">下载</a></p>
</div>

两个分支能通过**每一个单割检验**，为什么合起来仍然不可能？打开[在线实验](https://smart-turtle.github.io/MathForge-ATG/?lang=zh&lab=cuts)，切换位置顺序，看结论怎样变化。你还可以复制不带答案的题目发给 AI，或复制 Python 命令在本地复算。

~~~sh
npx skills add Smart-turtle/MathForge-ATG --skill mathforge
~~~

[![两个分支通过全部七个单割检验，但联合界只有三分之一](assets/preview-zh.png)](https://smart-turtle.github.io/MathForge-ATG/?lang=zh&lab=cuts)

## 快速开始

**直接在浏览器使用**　试试[联合割](https://smart-turtle.github.io/MathForge-ATG/?lang=zh&lab=cuts)、[拖动共享指标](https://smart-turtle.github.io/MathForge-ATG/?lang=zh&lab=geometry)、[改变误差预算](https://smart-turtle.github.io/MathForge-ATG/?lang=zh&lab=rank)，或[挑战 24 题](https://smart-turtle.github.io/MathForge-ATG/?lang=zh#benchmark)。网页在浏览器内计算，无需登录或 API 密钥。分享链接会保留当前实验的参数。

**安装给 AI 助手**　在已有 Node.js 和 npx 的项目目录中运行页首命令，按安装器提示选择助手。要给当前项目的 Codex 安装一份文件副本，可运行

~~~sh
npx skills add Smart-turtle/MathForge-ATG --skill mathforge -a codex --copy
~~~

也可把[技能压缩包](https://github.com/Smart-turtle/MathForge-ATG/releases/latest/download/mathforge-skill.zip)解压到 `.agents/skills/`，或将 [mathforge 文件夹](skills/mathforge/)放进对应助手的技能目录。Claude Code 项目可使用 `.claude/skills/`。确认有 `mathforge/SKILL.md`、`scripts/` 和 `references/` 后，新开会话试一题。

> 用 $mathforge 审查这一说法。只要每个割上的总秩都足够，就能找到一个同时实现所有割的张量网络。请指出第一处推理缺口，并给出可核验的反例。

处理普通数学题时，也可以说“请审查我的证明，定位第一处不成立的推理。能修补就给出完整证明，否则尝试构造最小反例”。技能提供研究步骤、参考资料和计算工具。模型与执行权限由你的助手环境提供。

**只用 Python**　仓库中的计算器、题库和核心测试只需 Python 3.10 以上版本及其标准库。

~~~sh
git clone https://github.com/Smart-turtle/MathForge-ATG.git
cd MathForge-ATG
python skills/mathforge/scripts/atg_source.py --card R1 R3 --json --lang zh
~~~

## 七个单割全通过为什么仍然无解

A、B、C、D 共享一个 6 值指标。两个分支分别只能在 ABC 和 BCD 上共享一个 5 值指标。对任一非平凡割，两项的秩上限之和都至少为 6。按 ABCD 顺序列出前缀割就能看到各自的瓶颈。

|分支|A 与 BCD|AB 与 CD|ABC 与 D|最小比值|
|---|---:|---:|---:|---:|
|ABC|5|5|1|1/6|
|BCD|1|5|5|1/6|
|目标|6|6|6|1|

在 B、C 两点用全 1 向量收缩。目标变成 $I_6$。第一项在最后一割秩至多 1，第二项在第一割秩至多 1，因此收缩后的和秩至多 2。即使允许加 6 的任意整倍数精确修正，收缩后的近似矩阵模 6 仍是单位阵，行列式非零，秩必须为 6，矛盾。

下面故意从较难看出问题的 BADC 顺序开始。搜索器会找出共同顺序，给出“单割均未排除，联合比值 $1/3<1$”的证据。命令适用于 PowerShell 和 bash。

~~~sh
'{"sites":["B","A","D","C"],"labels":[[["A","B","C","D"],6]],"branches":[[[["A","B","C"],5]],[[["B","C","D"],5]]]}' | python skills/mathforge/scripts/atg.py search
~~~

想看下界和构造恰好相遇的情形，可以读[最小相对平方误差为 7/16 的完整例子](examples/README.md#多割构造)。`realize` 会从稀疏单位项重建展平矩阵，逐割检查秩和误差。

## 工具箱内容

|用途|入口|
|---|---|
|解题、审证明、找反例、检查形式化声明|[技能入口](skills/mathforge/SKILL.md)和[研究流程](skills/mathforge/references/research.md)|
|选择 ATG 方法|26 张中英双语方法卡，分为[秩与网络](skills/mathforge/references/zh/atg-rank.md)、[几何与模比较](skills/mathforge/references/zh/atg-geometry.md)、[数域与预算](skills/mathforge/references/zh/atg-adelic.md)、[应用归约](skills/mathforge/references/zh/atg-applications.md)|
|独立复算|[11 个可执行示例](skills/mathforge/references/atg-use.md)，支持精确分数、秩运算和区间包围|
|定位定理|[原文清单](skills/mathforge/references/atg-sources.json)和离线索引，收录 7,324 处标签，方法卡直接引用其中 101 个不同的“论文代号＋标签”组合|
|测试 AI|[24 道双语题](benchmark/README.md#中文使用方法)，题目与答案分离，支持导出、评分、人工证明审查|
|复查有限引理|[Lean 4 文件](skills/mathforge/scripts/ATGCut.lean)，含四条引理及公理检查|

## 复现检查

~~~sh
python -B -m unittest discover -s tests
python -B benchmark/run.py check
node tests/browser_math.cjs
~~~

Node 测试遍历 46,080 组联合割参数和 37,248 组秩参数，抽取 425 组与 Python 交叉核验。[浏览器操作测试](tests/site_smoke.py)另需 Playwright 和 Chromium。离线演示可直接打开 `docs/index.html`。

本题库公开，部分题目和技能示例结构相似。答对选项与给出完整证明需要分开评价。程序自测结果不能用来推断模型解题能力提升幅度。

## Lean 4

项目固定 Lean 与 Mathlib v4.34.1。安装 Elan 后，在仓库根目录运行以下命令，首次运行需预留 Mathlib 依赖的存储空间。

~~~sh
lake exe cache get Mathlib.LinearAlgebra.Matrix.Rank Mathlib.Data.ZMod.Basic
lake env lean skills/mathforge/scripts/ATGCut.lean
~~~

四条声明覆盖模同余满秩、误差行估计、共享指标单割界和有限加权选择。检查所列公理均为 `propext`、`Classical.choice`、`Quot.sound`。网络到矩阵的归约、多割不等式与其余研究结论另有数学论证，未在这个 Lean 文件中全部形式化。

## 来源与适用范围

[原文查询指南](skills/mathforge/references/atg-use.md)采用 2026-12-26 核对的 [openai/math 固定版本](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2)，并列出相关独立论文。论文全文保留在上游，需要时可加 `--fetch` 获取指定文件并核对摘要。研究前沿问题仍应复查新版本、勘误和证明依赖。准确定位到预印本中的陈述，不代表已经独立验证其证明。

[中文分享图](assets/social-zh.png) · [贡献反例或勘误](CONTRIBUTING.md) · [原创内容 MIT 许可](LICENSE) · [来源与署名](skills/mathforge/NOTICE.md)
