---
title: "DeepSeek-V4.1-Flash-1017"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/deepseek/deepseek-v41-flash-1017?hl=zh-cn
---

DeepSeek-V4.1-Flash-1017 是 DeepSeek 对 [DeepSeek-V4.1-Flash](deepseek-v41-flash.md) 的一次小幅更新。它采用相同的多模态混合专家 (MoE) 架构，接受文本和图片输入，并具有高达 100 万个词元的上下文窗口。DeepSeek 报告称，与 DeepSeek-V4.1-Flash 相比，该模型在推理、编码、智能体和视觉基准测试中的表现均有所提升，同时输出更简短，任务完成速度更快。

`deepseek-v4.1-flash-1017-maas` 端点至少在 2026 年 12 月 31 日之前可用。我们可能会根据使用情况和需求延长可用时间。如需了解详情，请参阅[预览版模型的最低可用性](../../deprecations/open-models.md#minimum-availability)。

## 代管式 API (MaaS) 规范

[在 Model Garden 中查看](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas?hl=zh-cn)
[价格](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn)

| 模型 ID | `deepseek-v4.1-flash-1017-maas` |  |
| --- | --- | --- |
| 模态 | description 文本 输入和输出 photo 图片 仅输入 mic_off 音频 不支持 videocam_off 视频 不支持 |  |
| 功能 | - [函数调用](../../tools/function-calling.md) 支持 - [结构化输出](../../capabilities/control-generated-output.md) 支持 - [思考型](../capabilities/thinking.md) 支持 |  |
| 使用选项 | - [预配吞吐量](../../provisioned-throughput.md) 不支持 - [批量推理](../../capabilities/batch-inference.md) 不支持 - [Pay-as-you-go](../../deploy/consumption-options.md) 标准随用随付 支持 - [延迟层级](../../deferred-tier.md) 不支持 - [固定配额](../../quotas.md) 不支持 |  |
| 支持的区域 | **[模型可用性](../../../resources/locations.md)** | - 全球：`global` |
| **[机器学习处理](../../../resources/data-residency.md)** | - 全球：`global` |  |
| 配额 | - **`global`**：输出上限为 1,048,576，上下文长度为 1,048,576 |  |
| 版本 | - `deepseek-v4.1-flash-1017-maas` |  |

## 部署为自行部署的模型

如需自行部署模型，请前往 Model Garden 控制台中的 [DeepSeek-V4.1-Flash-1017 模型卡片](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1;publisherModelVersion=deepseek-v4.1-flash-1017?hl=zh-cn)，然后点击**部署模型**。如需详细了解如何部署开放模型，请参阅[从 Model Garden 部署开放模型](../../open-models/deploy-model-garden.md)。

## 后续步骤

- 在使用模型之前，请[向用户授予开放模型的使用权限](../grant-access-open-models.md)。
- 了解如何[针对开放模型调用 MaaS API](../call-open-model-apis.md)。
- 了解如何[对开放模型使用函数调用](../capabilities/function-calling.md)。
- 了解如何[为开放模型使用结构化输出](../capabilities/structured-output.md)。
