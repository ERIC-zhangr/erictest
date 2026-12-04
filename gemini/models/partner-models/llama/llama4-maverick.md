---
title: "Llama 4 Maverick 17B-128E"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/llama/llama4-maverick?hl=zh-cn
---

Llama 4 Maverick 17B-128E 是最大的 Llama 4 模型，可提供编码、推理和图片功能。它采用混合专家 (MoE) 架构，在 4,000 亿个总参数中，有 170 亿个有效参数和 128 个专家。Llama 4 Maverick 17B-128E 采用密集层与 MoE 层交替的结构，其中每个 token 都会激活一个共享专家外加 128 个路由专家中的一个。该模型预训练了 200 种语言，并通过精细的训练后流水线，针对高质量的聊天交互进行了优化。

Llama 4 Maverick 17B-128E 是一个多模态模型，适用于图片标注、视觉分析、视觉问答、创意文本生成、通用 AI 助理和复杂聊天应用。

## 代管式 API (MaaS) 规范

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/generative/multimodal/create/text?model=llama-4-maverick-17b-128e-instruct-maas&hl=zh-cn)
[在 Model Garden 中查看模型卡片](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama-4-maverick-17b-128e-instruct-maas?hl=zh-cn)

| 模型 ID | `llama-4-maverick-17b-128e-instruct-maas` |
| --- | --- |
| 发布阶段 | GA |
| 支持的输入和输出 | - 输入： 文本、 代码、 图片 - 输出： 文本 |
| 功能 |  |
| 使用类型 |  |
| 知识截点日期 | 2024 年 8 月 |
| 版本 | - `llama-4-maverick-17b-128e-instruct-maas` |
| 支持的区域 |  |
| 模型可用性 |  |
| 机器学习处理 |  |
| 配额限制 | us-east5： - 输出上限：8,192 - 上下文长度：524,288 |
| 价格 | 请参阅[价格](https://cloud.google.com/model-garden/partner-models/pricing?hl=zh-cn)。 |

## 部署为自行部署的模型

如需自行部署模型，请前往 Model Garden 控制台中的 [Llama 4 Maverick 17B-128E 模型卡片](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama4?hl=zh-cn)，然后点击**部署模型**。从 Model Garden 自行部署时，您可以从以下模型变体中进行选择：

- `llama-4-maverick-17b-128e`：预训练模型。
- instruction-tuned`llama-4-maverick-17b-128e-instruct`：采用 BF16
  精度的指令调优模型。
- `llama-4-maverick-17b-128e-instruct-fp8`：经过指令调优的模型，采用 FP8 量化。

如需详细了解如何部署和使用合作伙伴模型，请参阅[部署合作伙伴模型并发出预测请求](../../model-garden/use-models.md#deploy_a_partner_model_and_make_prediction_requests)。

## 注意事项

使用 Llama 4 Maverick 17B-128E 时，请注意以下事项：

- 托管式 MaaS 端点 (`llama-4-maverick-17b-128e-instruct-maas`) 以固定的 FP8 精度提供指令调优模型。您无法在托管式端点上更改量化格式；如需部署 BF16 或预训练变体，请从 Model Garden [自行部署模型](../../../index.md#self-deploy)。
- 每个请求最多可以包含三张图片。
- 与 Llama 的早期版本不同，MaaS 端点不使用 Llama Guard。如需使用 Llama Guard，请从 Model Garden 部署 Llama Guard，然后将提示和回答发送到该端点。与 Llama 4 相比，Llama Guard 的上下文窗口较小（128,000 个 token），并且仅接受在提示开头包含单张图片的请求。
