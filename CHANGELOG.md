# Changelog

## [Unreleased]

### Added

- README 增加 Skills CLI 一条命令安装入口与 Star 引导。
- README 增加 skills.sh 目录链接与徽章。

## [0.3.0] — 2026-12-29

### Added

- GitHub Actions CI，覆盖 Python 3.9–3.14、运行时测试、质量案例结构校验、smoke benchmark 与安装检查。
- 英文 README、Contributing、Security、Changelog 与 PR 模板。
- `examples/` 使用示例。
- README 的安装、验证与安全说明。
- 论文研究提案与实验路线图（`paper/`）。
- 工程 pilot harness 与首轮 Codex 结果；发现并修正资料校核席否决范围与场景交付物完整性提示词。
- Antigravity/Claude 第二模型家族 pilot；修正 reviewer 返回字符串 issues 时的报告渲染崩溃。

### Fixed

- 修正 README 中过时的运行时测试数量。
- 修正宿主集成文档中的 smoke benchmark 路径。
- 报告构建兼容 reviewer 以字符串返回 `issues`，避免 `render_report` 在 team 模式下崩溃。

## [0.2.0] — 2026-08-16

### Added

- 初版 SevenWriter：意图路由、内容契约、七维评分、改写与从零创作流程。
- 三人编辑部：资料校核、场景主笔、独立终审，并按场景覆盖全部任务。
- 学术稿的引文、指标口径与目标期刊检查。
- 小红书、社交帖子与短视频口播的高传播场景规则。
- 质量案例、smoke 基准与运行时测试。
