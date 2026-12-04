---
title: "Gemini Deep Research Agent"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/google/deep-research?hl=zh-cn
---

> **预览**
>
>
>
>
> 此产品或功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  正式发布前产品和功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

Gemini Deep Research 智能体是一款托管式 AI 智能体，旨在规划、执行和整合复杂的多步骤研究工作流。该智能体由 Gemini 提供支持，可浏览各种信息环境（包括公共网络和私有企业数据），生成全面的、附有引用的报告，从而加快明智决策。

如需详细了解如何开始使用 Deep Research，请参阅[使用 Gemini Deep Research 智能体](../use-deep-research.md)。

| 代理 ID | `deep-research-preview-04-2026` |  |
| --- | --- | --- |
| 支持的 API | - Interactions API |  |
| 支持的输入和输出 | - 输入： 文本、PDF - 输出： 文本、图片 |  |
| token 数量上限 | - 输入词元数上限：1,048,576 - 输出 token 数量上限：65,536 |  |
| 功能 |  |  |
| 使用选项 |  |  |
| 如需了解详情，请参阅[消费选项](../../models/deploy/consumption-options.md)。 |  |  |
| 技术规格 |  |  |
| **文档** description | - 每个提示的文件数量上限： 3,000 - 每个文件的页数上限： 3,000 - Cloud Storage 中每个文件的文件大小上限： 2 GiB 减去 500 KiB - 在控制台中直接本地上传的每个文件的文件大小上限： 7 MiB 内嵌（最多 50 MiB 暂存到 Cloud Storage） - 在控制台中导入 Google 云端硬盘文件时，每个文件的文件大小上限： 7 MB（总计 10 MB） - 默认分辨率 token 数： 560 - 适用于扫描版 PDF 的 OCR： 默认不使用 - 支持的 MIME 类型： `application/pdf`、 `text/plain` |  |
| 支持的区域 | 代理可用性 |  |
| 如需了解详情，请参阅 [Agent 位置](../../resources/agent-locations.md)。 |  |  |
| 知识截点日期 | 2025 年 1 月 |  |
| 配额名称 | 每分钟的有状态生成式 AI 互动创建请求数 |  |
| 结算标签 | `is_deep_research` |  |
| 支持的语言 | 请参阅[支持的语言](../../models/google-models.md#expandable-1)。 |  |
| 价格 | 请参阅[价格](../../generative-ai/pricing.md)。 |  |
