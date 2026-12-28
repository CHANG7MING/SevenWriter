# 论文研究进度

工作标题：**SevenWriter: Contract-First Multi-Agent Editorial Review for Chinese Writing**

目标：产出一篇能被 arXiv 收录、并提交到 Hugging Face Daily Papers 的实证论文。论文先把自己做成一个可复现的评测对象：内容契约、三人编辑部、独立终审与场景化评分是否真的改善了中文写作中的事实保真、场景适配和交付质量。

## 当前状态

- 已有 25 条质量案例、230 条 smoke 基准、21 项运行时测试与 CI。
- 已完成一个 3 case、3 个模型名的工程 pilot（Codex + Antigravity CLI，非正式结果）；见 [`pilot/README.md`](./pilot/README.md)。
- 已找到本地 Antigravity CLI：可调用 Claude Sonnet 5.5 等模型，但仍是 agentic wrapper；Claude CLI 直接调用余额不足。扩展质量案例公开已获同意。
- 还没有受控的模型对比实验、人工评测、论文草稿或 arXiv 版本。
- 当前仓库的 CI 验证的是代码行为；它不能替代论文需要的质量评测。
- #1 Paper of the Day 是 Hugging Face Daily Papers 的按天社区排名，不是论文录用结果，也不是必然目标。

## 文档

- [研究提案](./PROPOSAL.md)：研究问题、方法、实验设计、风险、时间表与资源需求。
- [工程 pilot](./pilot/README.md)：当前 harness、已发现问题与修复验证。
- [外部分享与招募草稿](./OUTREACH.md)：Linux.do 发帖草稿。

## 下一步

1. 确定受控模型后端与预算（Codex CLI 与 Antigravity CLI 可用，但都是 agentic wrapper；Claude CLI 余额不足，没有 raw API key）。
2. 将质量案例从 25 条扩展到可支撑盲评的规模。
3. 实现统一的实验与日志 harness。
4. 用 20–30 条 case 做 pilot，检查任务分布、评分口径和标注一致性。
5. 完成主实验、消融与人工评测，再写论文。

人工评测人员仍未确定；已准备好 Linux.do 招募草稿。扩展质量案例的公开已获同意。
