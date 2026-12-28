## 变更

<!-- 说明改了什么，以及为什么。 -->

## 验证

- [ ] `python -m unittest discover -s tests -v`
- [ ] `python benchmarks/quality/validate_quality_cases.py`
- [ ] `python scripts/sevenwriter.py benchmark benchmarks/smoke/cases.jsonl`

## 边界检查

- [ ] 没有把“降低 AI 检测器分数”当作目标
- [ ] 没有在示例、benchmark 或文档中编造事实、经历或引用
- [ ] 新增场景同时更新了路由、profile 与质量案例
- [ ] 文档中的计数、路径和链接与实际一致
