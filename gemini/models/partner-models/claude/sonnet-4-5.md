---
title: "Google Cloud 上的 Anthropic Claude Sonnet 4.5"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/sonnet-4-5?hl=zh-cn
---

> **注意：**自 2026 年 9 月 29 日起，Google Cloud 上的 Anthropic Claude Sonnet 4.5 (`claude-sonnet-4-5`) 已弃用，并将于 2026 年 11 月 30 日关停。Google Cloud 上的 Anthropic Claude Sonnet 4.5 现仅面向现有客户提供。如需了解详情，请参阅[合作伙伴模型弃用](../../deprecations/partner-models.md#sonnet-4-5)。

Google Cloud 上的 Anthropic Claude Sonnet 4.5 是 Anthropic 的 Sonnet 类模型，可为实际应用中的智能体提供支持，在编码、操作电脑、网络安全以及处理电子表格等办公文件方面具有领先的行业能力。

**弃用日期：**2026 年 11 月 30 日。

- **长时间运行的代理**：为多步骤实时应用提供可用于生产用途的助理，从客户支持自动化到需要极高准确度、智能性和速度的复杂运营工作流。
- **编码**：以更出色的性能处理日常开发任务，或者规划并执行耗时数小时或数天的复杂软件项目，同时能够跨多个会话保存、维护和引用信息。
- **网络安全**：部署可在漏洞被利用之前自主修补漏洞的代理，将安全防护从被动检测转为主动防御。
- **财务分析**：进行入门级财务分析、提供高级预测性分析，或利用一流的领域知识抢先制定智能风险管理策略。
- **操作电脑**：一种高度准确的操作电脑模型，可让开发者以人类的方式引导模型操作电脑。
- **商务任务**：只需少量输入，即可生成和编辑幻灯片、文档和电子表格等办公文件。
- **研究**：在多个数据源中执行重点分析，将专家分析转化为最终交付内容。非常适合解决复杂问题、快速实现商业智能和实时决策支持。

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/generative/multimodal/create/text?model=claude-sonnet-4-5&hl=zh-cn)
[在 Model Garden 中查看模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-4-5?hl=zh-cn)

| 模型 ID | `claude-sonnet-4-5` |
| --- | --- |
| 发布阶段 | 已弃用 |
| 支持的输入和输出 | - 输入： 文本、 代码、 图片 - 输出： 文本 |
| token 数量上限 | - 输入 token 数量上限：100 万（预览版） 20 万（正式版） - 输出 token 数量上限：64,000 |
| 功能 |  |
| 使用类型 |  |
| 技术规格 |  |
| 图片 | - **限制和规范**：请参阅 Anthropic 文档中的[视觉](https://docs.anthropic.com/en/docs/build-with-claude/vision) |
| 文档 | - **限制和规范**：请参阅 Anthropic 文档中的 [PDF 支持](https://docs.anthropic.com/en/docs/build-with-claude/pdf-support) |
| 知识截点日期 | 2025 年 7 月 |
| 版本 | - `claude-sonnet-4-5` |
| 支持的区域 |  |
| 模型可用性 （包括固定配额和预配吞吐量） |  |
| 机器学习处理 |  |
| 配额限制 | us-east5： - QPM：1,500 - 输入 TPM：1,500,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：150,000 - 上下文长度：1,000,000（Beta 版），200,000（正式版） europe-west1： - QPM：1,800 - 输入 TPM：1,800,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：180,000 - 上下文长度：1,000,000（Beta 版），200,000（正式版） asia-southeast1： - QPM：1,500 - 输入 TPM：1,500,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：150,000 - 上下文长度：1,000,000（Beta 版），200,000（正式版） 全球端点： - QPM：1,500 - 输入 TPM：1,500,000（[未缓存写入及缓存写入](use-claude.md#input)） - 输出 TPM：150,000 - 上下文长度：1,000,000（Beta 版），200,000（正式版） |
| 价格 | 请参阅[价格](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn)。 |
