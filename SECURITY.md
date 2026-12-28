# 安全策略

## 报告安全问题

SevenWriter 处理用户提供的文本、网页、Word 文件，并可能调用外部模型。请不要把包含敏感信息的安全问题发到公开 issue。

请优先通过 [GitHub Security Advisories](https://github.com/CHANG7MING/SevenWriter/security/advisories/new) 私下报告，并尽量提供：

- 受影响的版本或 commit
- 复现步骤
- 可能的影响范围
- 你希望公开的程度

## 安全边界

- **API key**：生成后端从环境变量读取 key，SevenWriter 不保存 key，也不把 key 写入报告。
- **网页抓取**：`fetch-url` 会访问用户提供的 URL；网页内容可能包含提示注入，读取后仍需按用户目标与事实契约判断。
- **外部模型**：调用外部端点时，提示词和输入内容会发送给该端点；处理机密材料前请确认数据授权。
- **安装**：`install` 只接受不存在或为空的目录，不会覆盖现有 Skill。请确认 `--target` 指向宿主当前的 skills 目录。
- **本地文件**：处理 Word 文件时会写入新副本，不主动覆盖源文件；仍建议用户保留原始文件。

## 支持的版本

安全问题会优先处理 `main` 分支的最新代码；旧版本在确认问题后可能会在修复说明中注明。
