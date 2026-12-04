---
title: "OpenAI gpt-oss 120B"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/openai/gpt-oss-120b?hl=zh-cn
---

OpenAI gpt-oss 120B 是一款拥有 1200 亿参数的开源权重语言模型，根据 Apache 2.0 许可发布。它尤其适合用于推理和函数调用应用场景。该模型专为在消费级硬件上进行部署而优化。

120B 模型在核心推理基准方面与 OpenAI o4-mini 几乎相当，同时可在单个 80GB GPU 上运行。

## 代管式 API (MaaS) 规范

[价格](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn)

| 模型 ID | `gpt-oss-120b-maas` |  |
| --- | --- | --- |
| 模态 | description 文本 输入和输出 hide_image 图片 不支持 mic_off 音频 不支持 videocam_off 视频 不支持 |  |
| 功能 | - [函数调用](../../tools/function-calling.md) 支持 - [结构化输出](../../capabilities/control-generated-output.md) 支持 - [思考](../capabilities/thinking.md) 不支持 |  |
| 使用选项 | - [预配吞吐量](../../provisioned-throughput.md) 不支持 - [批量推理](../../capabilities/batch-inference.md) 支持 - [Pay-as-you-go](../../deploy/consumption-options.md) 标准随用随付 支持 - [延迟层级](../../deferred-tier.md) 不支持 - [固定配额](../../quotas.md) 不支持 |  |
| 支持的区域 | **[模型可用性](../../../resources/locations.md)** | - 全球：`global` |
| **[机器学习处理](../../../resources/data-residency.md)** | - 多区域：`us` |  |
| 配额 | - **`global`**：输出上限为 131,072，上下文长度为 131,072 - **`us-central1`**：输出上限为 131,072，上下文长度为 131,072 |  |
| 版本 | - `gpt-oss-120b-maas` |  |

## 部署为自行部署的模型

如需自行部署模型，请前往 Model Garden 控制台中的 [gpt-oss 120B 模型卡片](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss?hl=zh-cn)，然后点击**部署模型**。如需详细了解如何部署和使用合作伙伴模型，请参阅[部署合作伙伴模型并发出预测请求](../../model-garden/use-models.md#deploy_a_partner_model_and_make_prediction_requests)。
