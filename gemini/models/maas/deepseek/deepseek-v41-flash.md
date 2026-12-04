---
title: "DeepSeek-V4.1-Flash"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/deepseek/deepseek-v41-flash?hl=zh-cn
---

DeepSeek-V4.1-Flash 是 DeepSeek 推出的一款多模态混合专家 (MoE) 模型，专为智能体和编码任务而构建。它接受文本和图片输入，上下文窗口最多可达 100 万个 token。在预填充期间，它会为每个词元激活 5520 亿个主干参数中的 80 亿个，从而使输入密集型智能体工作负载保持成本效益。

`deepseek-v4.1-flash-maas` 端点至少在 2026 年 11 月 28 日之前可用。我们可能会根据使用情况和需求扩大适用范围。
如需了解详情，请参阅[预览版模型的最低可用性](../../deprecations/open-models.md#minimum-availability)。

## 代管式 API (MaaS) 规范

[价格](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn)

| 模型 ID | `deepseek-v4.1-flash-maas` |  |
| --- | --- | --- |
| 模态 | description 文本 输入和输出 photo 图片 仅输入 mic_off 音频 不支持 videocam_off 视频 不支持 |  |
| 功能 | - [函数调用](../../tools/function-calling.md) 支持 - [结构化输出](../../capabilities/control-generated-output.md) 支持 - [思考型](../capabilities/thinking.md) 支持 |  |
| 使用选项 | - [预配吞吐量](../../provisioned-throughput.md) 不支持 - [批量推理](../../capabilities/batch-inference.md) 不支持 - [Pay-as-you-go](../../deploy/consumption-options.md) 标准随用随付 支持 - [延迟层级](../../deferred-tier.md) 不支持 - [固定配额](../../quotas.md) 不支持 |  |
| 支持的区域 | **[模型可用性](../../../resources/locations.md)** | - 全球：`global` |
| **[机器学习处理](../../../resources/data-residency.md)** | - 全球：`global` |  |
| 配额 | - **`global`**：输出上限为 1,048,576，上下文长度为 1,048,576 |  |
| 版本 | - `deepseek-v4.1-flash-maas` |  |

## 部署为自行部署的模型

如需自行部署模型，请前往 Model Garden 控制台中的 [DeepSeek-V4.1-Flash 模型卡片](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1?hl=zh-cn)，然后点击**部署模型**。如需详细了解如何部署和使用合作伙伴模型，请参阅[部署合作伙伴模型并发出预测请求](../../model-garden/use-models.md#deploy_a_partner_model_and_make_prediction_requests)。
