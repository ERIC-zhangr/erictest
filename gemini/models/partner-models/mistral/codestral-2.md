---
title: "Codestral 2"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/mistral/codestral-2?hl=zh-cn
---

Codestral 2 是 Mistral 专门用于代码生成的模型，具体是用于高精确度的中间填充 (FIM) 补全。该模型可以通过共享指令和补全 API 端点帮助开发者编写代码并与之交互。由于它掌握代码并能够用多种语言进行对话，因此可用于为软件开发者设计高级 AI 应用。

最新版本的 Codestral 2 相比上一版本 Codestral (25.01) 实现了显著升级：

- 接受的补全建议增加了 30%。
- 采纳建议后，保留的代码增加了 10%。
- 失控生成减少 50%，让您在进行较长编辑时更有信心。

在学术基准测试中，短上下文和长上下文 FIM 补全性能均有所提升。

- 代码生成：代码补全、建议、转换。
- 代码理解和文档：代码总结和说明。
- 代码质量：代码审核、重构、bug 修复和测试用例生成。
- 代码中间填充：用户可以使用提示定义代码的起点，并使用可选后缀和可选停止点定义代码的终点。然后，Codestral 模型将生成适合中间的代码，非常适合需要生成特定代码的任务。

Codestral 2 非常适合用于以下任务：

- 代码生成
- 中间填充补全
- 软件开发应用

[在 Model Garden 中查看模型卡片](https://console.cloud.google.com/agent-platform/publishers/mistralai/model-garden/codestral-2?hl=zh-cn)

| 模型 ID | `codestral-2` |
| --- | --- |
| 发布阶段 | GA |
| 支持的输入和输出 | - 输入： 文本、代码 - 输出： 文本 |
| 使用类型 |  |
| 版本 | - `codestral-2` |
| 支持的区域 |  |
| 模型可用性 |  |
| 机器学习处理 |  |
| 配额限制 | us-central1： - QPM：1,100 - 上下文长度：128,000 个 token europe-west4： - QPM：1,100 - 上下文长度：128,000 个 token |
| 价格 | 请参阅[价格](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn)。 |
