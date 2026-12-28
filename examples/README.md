# 示例

这些示例用于说明 SevenWriter 的判断方式。它们是合成输入，不是 benchmark，也不是唯一正确输出；质量回归案例在 [`benchmarks/quality`](../benchmarks/quality/)。

## 1. 客户进度回复：轻改

文件：[`client-follow-up.md`](./client-follow-up.md)

任务：保留财务确认、预计时间、明确反馈和继续联系的入口，只压缩重复表达。

```shell
python3 scripts/sevenwriter.py analyze examples/client-follow-up.md --profile communication
```

重点检查：

- “财务”“预计”“明天下午”不能被改掉或升级成保证；
- 不新增时间、金额或责任承诺；
- 礼貌表达是否必要，取决于真实关系与渠道，不能为了短而删除。

## 2. 学术摘要：诊断而不是润色掉风险

文件：[`academic-abstract.md`](./academic-abstract.md)

任务：先诊断论文摘要中的证据、引用和论断边界，不要补造实验、数据或引用。

```shell
python3 scripts/sevenwriter.py analyze examples/academic-abstract.md --profile professional
```

重点检查：

- “三个公开数据集”是否有具体名称与引用；
- “准确率提升 23.4%”的基线、指标、方差和比较条件是否齐全；
- “证明了”“完全解决”是否超出了证据；
- “代码与数据将在论文接收后公开”是承诺，不能删成事实，也不能替作者加码。

## 3. 小红书口播/帖子：创作但不虚构亲测

文件：[`xiaohongshu-brief.md`](./xiaohongshu-brief.md)

任务：基于真实流程写一篇分享帖，不把流程描述写成未做过的效率测试。

```shell
python3 scripts/sevenwriter.py analyze examples/xiaohongshu-brief.md --profile xiaohongshu
```

重点检查：

- 保留“12 本笔记”“两个晚上”“每次约 20 分钟”等真实边界；
- 可以设计选题、前三秒和互动问题，但不能声称“亲测提升 10 倍”；
- 明确这是个人流程分享，不是可复现实验或产品效果保证。

## 质量回归

```shell
python3 benchmarks/quality/validate_quality_cases.py
python3 scripts/sevenwriter.py benchmark benchmarks/smoke/cases.jsonl
```
