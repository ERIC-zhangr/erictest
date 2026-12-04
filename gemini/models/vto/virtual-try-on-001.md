---
title: "虚拟试穿"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/vto/virtual-try-on-001?hl=zh-cn
---

借助虚拟试穿模型 (`virtual-try-on-001`)，您可以根据自己提供的人像和商品照片生成虚拟试穿图片。

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/studio/media/generate;tab=image?hl=zh-cn)
[价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn)

| 模型 ID | `virtual-try-on-001` |  |
| --- | --- | --- |
| 模态 | text_ad_off 文本 不支持 photo 图片 输入和输出 mic_off 音频 不支持 videocam_off 视频 不支持 |  |
| 功能 | - [思考](../thinking.md) 不支持 - [系统指令](../prompts/system-instruction-introduction.md) 不支持 - [结构化输出](../capabilities/control-generated-output.md) 不支持 - [上下文缓存](../context-cache/context-cache-overview.md) 不支持 - [RAG 引擎](../../build/rag-engine/rag-overview.md) 不支持 - [调优](../tuning.md) 不支持 - [虚拟试穿](../capabilities/generate-virtual-try-on-images.md) 支持 - [Content Credentials (C2PA)](../content-credentials.md) 支持 - [人像生成](../../reference/rest/Shared.Types/PersonGeneration.md) 支持 |  |
| API | - [GenerateContent API](../../reference/models/inference.md) 支持 - [Interactions API](../capabilities/interactions.md) 不支持 - [Gemini Live API](../live-api.md) 不支持 - [Count Tokens API](../capabilities/get-token-count.md) 不支持 - [Chat Completions API](../migrate/openai/overview.md) 不支持 |  |
| 使用选项 | - [预配吞吐量](../provisioned-throughput.md) 支持 - [批量推理](../capabilities/batch-inference.md) 不支持 - [Pay-as-you-go](../deploy/consumption-options.md) 标准随用随付 支持 - [延迟层级](../deferred-tier.md) 不支持 - [固定配额](../quotas.md) 不支持 |  |
| 技术规格 | **图片** photo | - 每个提示的图片数量上限：2 - 内嵌数据或通过控制台直接上传的每个文件的文件大小上限：7 MB - 每个提示的输出图片数量上限：4 - 支持的宽高比：与输入图片相同 - 支持的分辨率：与输入图片相同 - 支持的 MIME 类型： `image/png`、`image/jpeg` |
| **参数默认值** tune | - candidateCount：1-4 |  |
| 支持的区域 | **[模型可用性](../../resources/locations.md)** | - 美国：`us-central1`、`us-east1`、`us-east4`、`us-east5`、`us-south1`、`us-west1`、`us-west4` - 加拿大：`northamerica-northeast1` - 欧洲：`europe-west1`、`europe-west4`、`europe-west8`、`europe-west9`、`europe-southwest1`、`europe-north1` - 亚太地区：`asia-northeast1`、`asia-southeast1` - 中东：`me-central1` |
| **[标准 PayGo](../standard-paygo.md)** | - 美国：`us-central1`、`us-east1`、`us-east4`、`us-east5`、`us-south1`、`us-west1`、`us-west4` - 加拿大：`northamerica-northeast1` - 欧洲：`europe-west1`、`europe-west4`、`europe-west8`、`europe-west9`、`europe-southwest1`、`europe-north1` - 亚太地区：`asia-northeast1`、`asia-southeast1` - 中东：`me-central1` |  |
| **[预配吞吐量](../provisioned-throughput/supported-models.md)** | - 美国：`us-central1`、`us-east1`、`us-east4`、`us-east5`、`us-south1`、`us-west1`、`us-west4` - 加拿大：`northamerica-northeast1` - 欧洲：`europe-west1`、`europe-west4`、`europe-west8`、`europe-west9`、`europe-southwest1`、`europe-north1` - 亚太地区：`asia-northeast1`、`asia-southeast1` - 中东：`me-central1` |  |
| 版本 | - `virtual-try-on-001` |  |

† 列出的弃用日期是指 Gemini Enterprise Agent Platform 停止支持该模型的日期。在这些日期过后，您可能仍可通过 Gemini API 访问这些模型。Gemini API 并非 Google Cloud 产品，并受其自身服务条款的约束。如需了解详情，请参阅 [Gemini API 文档](https://ai.google.dev/?hl=zh-cn)。
