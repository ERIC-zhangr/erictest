---
title: "Muse Wonder"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta/muse-wonder-1-0?hl=zh-cn
---

> **预览**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

Meta 的 Muse Wonder 是一款高性能推理模型，专为复杂的软件工程和长跨度智能体工作而打造。在多步骤编码、自主智能体和操作电脑工作流中，它会规划任务、委派给子智能体、并行调用工具，并从错误中恢复。它接受文本和图片输入，上下文窗口为 100 万个 token。

对全球 `/locations/global/publishers/meta/v1/responses` 端点的请求会在 `model` 字段中传递裸模型 ID `muse-wonder-1.0`。如需查看示例请求，请参阅[使用 Meta 模型](../meta.md#use-meta-models)。

[在 Model Garden 中查看模型卡片](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/muse-wonder-1.0?hl=zh-cn)

| 模型 ID | `meta/muse-wonder-1.0` |
| --- | --- |
| 发布阶段 | 预览版 |
| 支持的输入和输出 | - 输入： 文本、图片 - 输出： 文本 |
| token 数量上限 | - 输入词元数上限：1,048,576 |
| 功能 |  |
| 使用类型 |  |
| 版本 | - `meta/muse-wonder-1.0` |
| 支持的区域 |  |
| 模型可用性 |  |
| 配额限制 | 全球端点： - 上下文长度：1,048,576 |
| 价格 | 请参阅[价格](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn)。 |

## 推理参数和限制

发送请求时，请注意以下推理参数和限制：

- **推理工作量：**将 `reasoning.effort` 设置为 `minimal`、`low`、`medium`、`high` 或 `xhigh`。`max`在 Google Cloud上不可用，且`none`不受支持。每个努力程度级别的价格都相同。
- **推理输出：**不返回推理摘要。推理内容仅以加密形式返回，用于多轮重放。
- **工具调用：**支持内置工具调用，可并行调用多个工具。
  `tool_choice` 仅支持 `auto`（不支持 `none`、`required` 和命名函数选项）。
- **建议的采样：**`temperature` `1.0`、`top_p` `1.0`（`top_k` 已停用）。
- **已知限制：**不支持音频、视频和 PDF 输入、聊天补全以及有状态响应存储 (`store: true`)。该模型的视觉和空间推理能力有限，尤其是在 3D 任务中。如需查看完整的功能列表，请参阅本页前面的表格。
- **使用限制：**Muse Wonder 不适合未满 18 周岁的人员使用。

## 后续步骤

- 使用[使用 Meta 模型](../meta.md#use-meta-models)发送请求。
- 在 [Google Cloud Marketplace 中查看 Muse Wonder](https://console.cloud.google.com/marketplace/product/meta/muse-wonder-1-0?hl=zh-cn)。
- 阅读 [Muse Wonder 模型卡片](https://research.meta.ai/static/muse-wonder-model-card)，并探索 [Meta Model API 文档](https://dev.meta.ai/docs)。
- 查看 [Meta 模型 API 服务条款](https://dev.meta.ai/legal/terms-of-service)和[使用限制政策](https://dev.meta.ai/legal/acceptable-use-policy)，这些条款和政策与 Google Cloud Marketplace 服务条款一并适用。
