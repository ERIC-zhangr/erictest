---
title: "Google Cloud 上的 Anthropic Claude Sonnet 5.5"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/sonnet-5-5?hl=zh-cn
---

Google Cloud 上的 Anthropic Claude Sonnet 5.5 专为大规模编码、智能体和专业工作而打造。如需了解完整信息，请参阅 [Anthropic 的文档](https://platform.claude.com/docs/en/models/sonnet-5-5/overview)。

**弃用日期：**不早于 2027 年 9 月 28 日。

除了 Google Cloud 上的 Anthropic Claude Sonnet 5 的功能之外，Google Cloud 上的 Anthropic Claude Sonnet 5.5 还添加了以下功能：

- **新的思考类型值**：Google Cloud 上的 Anthropic Claude Sonnet 5.5 添加了新的 `thinking.type` 值 `between_tools`，这是此模型上可用的最低思考设置。Google Cloud 上的 Anthropic Claude Sonnet 5.5 不支持 `thinking: {"type": "disabled"}`。如果您想关闭思考功能，或尽可能接近关闭状态，请使用 `between_tools`。使用 `between_tools` 时，模型不会进行扩展思考，并且它在工具调用之间写入的简短进度更新会作为包含更新文本的思考块返回。回答格式保持不变。
- **自适应思考**功能可以开启或关闭。

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-5-5?hl=zh-cn)
[在 Model Garden 中查看模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-5-5?hl=zh-cn)

| 模型 ID | `claude-sonnet-5-5` |
| --- | --- |
| 发布阶段 | GA |
| 支持的输入和输出 | - 输入： 文本、图片、PDF - 输出： 文本 |
| token 数量上限 | - 输入 token 数量上限：1,000,000 - 输出 token 数量上限：128,000 |
| 功能 |  |
| 使用类型 |  |
| 技术规格 |  |
| 图片 | - **限制和规范**：请参阅 Anthropic 文档中的[视觉](https://docs.anthropic.com/en/docs/build-with-claude/vision) |
| 文档 | - **限制和规范**：请参阅 Anthropic 文档中的 [PDF 支持](https://docs.anthropic.com/en/docs/build-with-claude/pdf-support) |
| 版本 | - `claude-sonnet-5-5` |
| 支持的区域 |  |
| 模型可用性 （包括固定配额和预配吞吐量） |  |
| 机器学习处理 |  |
| 配额限制 | us（美国多区域）： - QPM：1,250 - 输入 TPM：12,500,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：1,250,000 - 上下文长度：1,000,000 eu（欧洲多区域）： - QPM：1,250 - 输入 TPM：12,500,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：1,250,000 - 上下文长度：1,000,000 全球端点： - QPM：2,500 - 输入 TPM：25,000,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：2,500,000 - 上下文长度：1,000,000 |
| 价格 | 请参阅[价格](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn)。 |
