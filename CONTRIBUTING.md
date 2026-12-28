# 参与 SevenWriter

SevenWriter 的目标不是“更像人”或“绕过检测器”，而是把写作变成可检查的质量控制流程：先保护事实与承诺，再处理场景、结构、语气和文风。

## 开发环境

只需要 Python 3.9+，核心运行时和测试都使用标准库，不需要安装第三方依赖。

```shell
python3 -m unittest discover -s tests -v
python3 benchmarks/quality/validate_quality_cases.py
python3 scripts/sevenwriter.py benchmark benchmarks/smoke/cases.jsonl
```

CI 会在 Python 3.9–3.14 上运行这些检查，并验证 `install` 命令可以把 Skill 安装到空目录。

## 贡献原则

1. **事实先行。** 任何写作改进都不能把未知改成确定，不能编造经历、数据、引用或链接。
2. **不追逐检测器。** AI 检测器只能是外部弱信号；不要通过错别字、随机口语词或破碎句式降低检测分数。
3. **场景优先于通用规则。** 新规则要说明适用场景和边界，不能把客户回复、学术写作、小红书或口播的标准混在一起。
4. **规则命中只是证据。** 改进 analyzer/scorer 时，不要用“命中某个模式”直接替代上下文判断。
5. **新增场景要完整。** 同时更新 `runtime/router.py`、对应 profile、至少一条质量案例，以及必要的测试。
6. **不复制参考内容。** 外部 Skill、提示词、人设和专有措辞只能用于研究，不进入仓库或示例。
7. **保持安装安全。** 不猜测宿主路径，不覆盖已有 Skill，不把 API key 写入文件。

## 新增内容时需要同步

- `references/` 的契约、评分、审核边界是否仍一致
- `profiles/` 与 `runtime/router.py` 的场景覆盖是否一致
- `benchmarks/quality/cases.jsonl` 是否覆盖新场景
- README / README_EN 中的功能、安装、验证计数与链接
- `CHANGELOG.md` 的 Unreleased 记录

## 提交 PR

请填写 PR 模板中的验证与边界检查。如果改动会改变公开行为，请补充一个可复现的测试或 benchmark 案例；如果只是文档修正，也请说明受影响的路径。

安全问题请不要公开提 issue，按 [`SECURITY.md`](./SECURITY.md) 私下报告。
