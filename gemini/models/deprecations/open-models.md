---
title: "开放模型弃用"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deprecations/open-models?hl=zh-cn
---

本页列出了通过模型即服务 (MaaS) 提供的开放模型的弃用和停用详情。

## 关键词

- **弃用**：当模型达到**弃用日期**时，我们会发出通知，说明该模型计划停用。在弃用期间，模型端点对于现有工作负载仍然有效，以便您规划和实施迁移，但不会添加任何新功能或更新，并且可能会限制对端点的新使用。
- **弃用**：当模型达到**弃用日期**时，模型端点会永久停用，并且不再可供访问或受支持。调用已停用模型 ID 的 API 请求将失败。

## 预览版模型的最低可用性

在预览版发布阶段提供的开放模型自发布之日起至少可用 45 天。Google 可能会根据使用情况和需求延长此期限。

此期限是最低期限，而不是计划的弃用期限。如果模型被弃用，我们会在本页上公布弃用信息以及模型的停用日期，并且端点在整个弃用期间保持有效，以便您规划和实施迁移。

## 弃用和停用详情

下表列出了通过模型即服务 (MaaS) 提供的开放模型的弃用和停用时间表，以及建议的自行部署替代方案。如需详细了解如何在 Model Garden 上自行部署
模型，请参阅[自行部署的 模型概览](../model-garden/self-deployed-models.md)。
或者，您可以在弃用日期之前将工作负载迁移到替代的托管端点。

| 模型 ID | 弃用日期 | 弃用日期 | 自行部署替代方案 |
| --- | --- | --- | --- |
| `deepseek-ocr-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 上自行部署 DeepSeek-OCR](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-ocr?hl=zh-cn) |
| `deepseek-r1-0528-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 上自行部署 DeepSeek-R1](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-r1?hl=zh-cn) |
| `deepseek-v3.2-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 上自行部署 DeepSeek-V3.2](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v3-2?hl=zh-cn) |
| `deepseek-v3.1-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 上自行部署 DeepSeek-V3.1](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v3-1?hl=zh-cn) |
| `glm-5-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 上自行部署 GLM 5](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5?hl=zh-cn) |
| `glm-4.7-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 上自行部署 GLM 4.7](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-4.7?hl=zh-cn) |
| `gpt-oss-20b-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 上自行部署 GPT OSS](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss?hl=zh-cn) |
| `kimi-k2-thinking-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 上自行部署 Kimi K2](https://console.cloud.google.com/agent-platform/publishers/moonshotai/model-garden/kimi-k2?hl=zh-cn) |
| `llama-3.3-70b-instruct-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 上自行部署 Llama 3.3](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama3-3?hl=zh-cn) |
| `minimax-m2-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 上自行部署 MiniMax M2](https://console.cloud.google.com/agent-platform/publishers/minimaxai/model-garden/minimax-m2?hl=zh-cn) |
| `multilingual-e5-large-instruct-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 上自行部署 E5 文本嵌入](https://console.cloud.google.com/agent-platform/publishers/intfloat/model-garden/e5?hl=zh-cn) |
| `multilingual-e5-small-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 上自行部署 E5 文本嵌入](https://console.cloud.google.com/agent-platform/publishers/intfloat/model-garden/e5?hl=zh-cn) |
| `qwen3-235b-a22b-instruct-2507-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 上自行部署 Qwen3](https://console.cloud.google.com/agent-platform/publishers/qwen/model-garden/qwen3?hl=zh-cn) |
| `qwen3-coder-480b-a35b-instruct-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 上自行部署 Qwen3 Coder](https://console.cloud.google.com/agent-platform/publishers/qwen/model-garden/qwen3-coder?hl=zh-cn) |
| `qwen3-next-80b-a3b-instruct-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 上自行部署 Qwen3 Next](https://console.cloud.google.com/agent-platform/publishers/qwen/model-garden/qwen3-next?hl=zh-cn) |
| `qwen3-next-80b-a3b-thinking-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 上自行部署 Qwen3 Next](https://console.cloud.google.com/agent-platform/publishers/qwen/model-garden/qwen3-next?hl=zh-cn) |
