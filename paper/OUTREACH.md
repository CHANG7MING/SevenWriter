# 外部分享与招募草稿

## Linux.do

建议分类：**分享创造** 或 **开发调优**。发帖前确认社区当日规则；不要把它写成 star 交换或 HF 金标求助。

### 标题

我做了 SevenWriter：一个面向 AI Agent 的中文写作与审稿 Skill，想找 3 位盲评人把论文做扎实

### 正文

大家好，我是 CHANG7AN。

最近我在做一个开源项目 [SevenWriter](https://github.com/CHANG7MING/SevenWriter)：面向 AI Agent 的中文写作、改写、诊断与质量控制 Skill。它不是一个“去 AI 味”的提示词合集，而是把写作拆成可以验收的流程：

- 先把事实、数字、名次、承诺、链接和交付格式写成**内容契约**；
- 由**资料校核、场景主笔、独立终审**三个席位依次工作；终审使用新上下文，不查看主笔的自评分；
- 资料校核与终审可以基于证据否决，而不是用平均分把问题抹平；
- 根据七维评分和位置化问题清单做修复；
- 覆盖客服沟通、邮件、SEO/GEO、长文、学术、小红书、短视频、协议与合规等场景。

为什么做这个：我见过很多中文写作提示词，只解决“听起来更自然”，但没有解决 AI 写作里更麻烦的部分——把事实改坏、把不确定写成保证、把审批流程说成已完成、把不同渠道写成同一种客服腔。SevenWriter 想把这些边界显式化、可检查化。

目前仓库有：

- 21 项运行时测试、25 条一级场景质量案例、230 条 smoke 基准；
- 每个 commit 都在 Python 3.9–3.14 上跑 CI；
- 一个工程 pilot：用 Codex 和 Antigravity 两个不同模型家族，比较单 Agent 与三人编辑部。

Pilot 目前还是工程验证，不是论文结果，也没有人工评测。但我们已经用它发现了两个真实问题并修复：资料校核席不要把“待修原稿里的错误”当成否决理由，主笔和终审也不能漏掉场景要求的完整交付物。

我正在把这件事整理成一篇研究论文，论文计划和研究提案在仓库的 [`paper/`](https://github.com/CHANG7MING/SevenWriter/tree/main/paper) 目录里。现在最缺的是独立盲评，而不是更多 prompt：

- 想找 **3 位有中文写作、编辑、客服、学术或内容运营经验的朋友**，参与后续的小规模盲评；
- 想听听用过 Claude Code、Codex、Antigravity 或其他 Agent 的人对工作流的批评；
- 也欢迎做 multi-agent、写作评测或中文写作工具的人指出实验设计的问题。

当前没有任何“HF Daily Paper #1”之类的宣称；目标是先把评测和数据做扎实，再考虑 arXiv 和 Hugging Face Daily Papers。盲评的时间、流程和是否需要报酬会另行确认，不会要求你公开任何私人文本。

仓库：[CHANG7MING/SevenWriter](https://github.com/CHANG7MING/SevenWriter)  
研究提案：[paper/PROPOSAL.md](https://github.com/CHANG7MING/SevenWriter/blob/main/paper/PROPOSAL.md)  
工程 pilot 说明：[paper/pilot/README.md](https://github.com/CHANG7MING/SevenWriter/blob/main/paper/pilot/README.md)

如果不适合发在这个分类，或者你觉得项目定位说得不清楚，直接指出问题就好。比起 star，我更想先搞清楚这套方法到底有没有用。
