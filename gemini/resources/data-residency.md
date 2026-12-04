---
title: "数据驻留"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency?hl=zh-cn
---

以静态方式存储在客户所选位置的数据会一直以静态方式存储在该[位置](https://cloud.google.com/about/locations?hl=zh-cn)，而不会因客户请求调用的 Gemini Enterprise Agent Platform 端点而发生变化。

全球端点列在[部署和端点](locations.md)页面上。提交到 `global` 端点的请求可能会在全球任何 Google Cloud 位置进行处理，因此不提供任何数据驻留保证。如需查看Google Cloud 数据中心位置列表，请参阅 [Cloud 位置](https://cloud.google.com/about/locations?hl=zh-cn)。

## 数据的存储和处理位置

Gemini Enterprise Agent Platform 可让您清楚地了解数据的存储位置（“静态”）以及实际模型计算（“机器学习处理”）发生的位置。

### 1. 静态数据（存储）

当您在 Agent Platform 上存储数据（例如自定义模型权重或元数据）时，这些数据会实际存储在您选择的特定 Google Cloud 位置。无论您使用哪个端点调用模型，此驻留都会保持不变。

### 2. 机器学习处理（使用中）

*机器学习处理*是指处理数据以生成模型权重（调优和训练）或将模型应用于数据以进行模型推理的方法。此处理的地理位置取决于您选择的端点：

- **管辖区多区域端点**：使用管辖区端点时，机器学习处理会保留在特定地理区域（例如美国或欧盟）内。

  > **注意：**欧盟多区域 (`eu`) 端点严格涵盖欧盟成员国境内的数据驻留。此端点不包括欧盟政治边界以外的地理区域，包括英国和瑞士。

  - **运营效率（统一容量）**：多区域端点可消除区域级资源孤岛。您无需为各个区域（例如 `us-central1` 和 `us-east4`）购买和管理单独的预配吞吐量分配，而是可以部署一个涵盖整个管辖边界（例如美国）的预配吞吐量承诺。
  - **优先随用随付和预配吞吐量溢出**：当您向 `us` 或 `eu` 多区域端点发送[优先随用随付](../models/priority-paygo.md)请求时，机器学习处理会保留在该端点的管辖范围内。此承诺也适用于以下情况：

    如需查看支持区域级和多区域级机器学习处理的功能列表，请参阅[支持的功能](supported-capabilities.md)。

    - 由于没有可用的备用优先级容量，请求已降级为 Standard PayGo (`ON_DEMAND`)。
    - 预配吞吐量溢出流量会以 `X-Vertex-AI-LLM-Shared-Request-Type: priority` 标头发送。

  - **合规性支持**：多区域端点提供所需的使用中数据隔离控制措施，有助于满足严格的监管框架要求。虽然多区域端点是遵守美国国防部 (DoD) 影响级别 5 (IL5) 或《国际武器贸易条例》(ITAR) 要求的基础技术能力，但要完全实现合规，还需要更广泛的客户管理架构、身份和访问权限控制。

    > **重要提示：**未明确列为支持美国多区域的模型不符合 DoD IL5 承诺。IL5 客户负责通过配置[组织政策](https://docs.cloud.google.com/docs/security/compliance/restrict-endpoint-usage?hl=zh-cn)来阻止全球端点流量，从而限制对全球端点上的这些模型的访问。

- **位置端点**：这些端点（例如 `us-central1`、`europe-west1`）可确保机器学习处理完全在与该区域关联的更广泛的多区域或国家/地区管辖范围内进行（例如，对 us-central1 的请求在美国境内处理）。

  对于欧洲区域，本地境内处理因模型类型而异（例如，特定模型可能在法国或德国进行本地处理，而其他模型则在更广泛的欧盟多区域边界内处理）。如需了解每个模型和位置的确切机器学习处理承诺，请参阅[以下部分](../index.md#supported-models)。

  - **合规性**：虽然位置端点符合标准的企业数据治理和主权要求（例如 GDPR 和 HIPAA），但需要专门的政府隔离框架（例如 DoD IL5 或 ITAR）的工作负载应部署在管辖区端点上，作为更广泛的合规架构的一部分。

- **全球端点**：全球端点可在全球任何位置路由和处理数据，而不受特定地理区域的限制。这些端点（例如 `https://aiplatform.googleapis.com`）不会在主机名中指定区域。它们旨在通过尽可能靠近客户端终止 TLS 会话来最大限度地提高可用性并最大限度地减少延迟，但它们不提供区域隔离或数据驻留保证。

## 支持的模型

本部分中的表格按模型类别列出了各个模型对机器学习处理的区域支持情况：

- [Google 模型](../index.md#ml-processing-google-models)
- [合作伙伴模型](../index.md#ml-processing-partner-models)
- [开放式模型](../index.md#ml-processing-open-models)

> **注意：**下表中的对勾标记表示进行机器学习处理的地理边界，而不是模型支持的端点类型。当您调用受支持的 `us` 或 `eu` 多区域端点，或者受支持的美国或欧盟单区域端点时，**美国多区域**或**欧盟多区域**下的对勾标记适用。例如，`gemini-embedding-001` 不支持 `us` 或 `eu` 多区域端点，但对美国或欧盟单区域端点（例如 `us-central1` 或 `europe-west4`）的请求会在该多区域内处理。如需查看每个模型支持的端点列表，请参阅[部署和端点](locations.md)。

### Google 模型

如需了解哪些 Gemini 生成模型功能支持数据驻留，请参阅[支持的功能](supported-capabilities.md)。

[支持的功能](supported-capabilities.md)适用于 Gemini 生成模型，其中美国和欧盟以外的区域级在线机器学习处理需要单可用区预配吞吐量。旧版文本嵌入模型（`text-embedding-004`、`text-embedding-005` 和 `text-multilingual-embedding-002`）在 2027 年 4 月 1 日停用之前，将遵循下表中每个模型的在线和批量机器学习处理位置。`gemini-embedding-001` 和 `gemini-embedding-2` 仅在美国和欧盟多区域提供机器学习处理数据驻留承诺。

| 模型 | 美国多区域 | 欧盟多区域 | 巴西 (southamerica-east1) | 加拿大 (northamerica-northeast1) | 法国 (europe-west9) | 德国 (europe-west3) | 荷兰 (europe-west4) | 英国 (europe-west2) | 澳大利亚 (australia-southeast1) | 印度 (asia-south1) | 日本 (asia-northeast1) | 新加坡 (asia-southeast1) | 韩国 (asia-northeast3) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gemini 4 Neon (`gemini-4-neon`) | | | | | | | | | | | | | |
| Gemini 4 Neon for cyber (`gemini-4-neon-cyber-permissive`) | | | | | | | | | | | | | |
| Gemini 4 Hydrogen (`gemini-4-hydrogen`) | | | | | | | | | | | | | |
| Gemini 4 Carbon (`gemini-4-carbon`) | | | | | | | | | | | | | |
| Gemini 4 Argon (`gemini-4-argon`) | | | | | | | | | | | | | |
| Gemini 4 Argon Cyber Permissive (`gemini-4-argon-cyber-permissive`) | | | | | | | | | | | | | |
| Gemini 3.8 Live (`gemini-3.8-live`) | | | | | | | | | | | | | |
| Gemini 3.8 Flash (`gemini-3.8-flash`) | | | | | | | | | | | | | |
| Gemini 3.8 Flash Cyber (`gemini-3.8-flash-cyber`) | | | | | | | | | | | | | |
| Gemini 3.7 Flash (`gemini-3.7-flash`) | | | | | | | | | | | | | |
| Gemini 3.6 Flash (`gemini-3.6-flash`) | | | | | | | | | | | | | |
| Gemini 3.5 Flash-Lite (`gemini-3.5-flash-lite`) | | | | | | | | | | | | | |
| Gemini 3.5 Flash (`gemini-3.5-flash`) | | | | | | | | | | | | | |
| Gemini 3.5 Transcribe (`gemini-3.5-transcribe, gemini-3.5-transcribe-live`) | | | | | | | | | | | | | |
| Gemini 3.1 Flash Image (`gemini-3.1-flash-image`) | | | | | | | | | | | | | |
| Gemini 3.1 Flash-Lite (`gemini-3.1-flash-lite`) | | | | | | | | | | | | | |
| Gemini 2.5 Flash Live API Native Audio (`gemini-live-2.5-flash-native-audio`) | | | | | | | | | | | | | |
| Gemini 2.5 Flash, 128k (`gemini-2.5-flash`) | | | | | | | | | | | | | |
| Gemini 2.5 Flash, 1M (`gemini-2.5-flash`) | | | | | | | | | | | | | |
| Gemini 2.5 Flash Image (`gemini-2.5-flash-image`) | | | | | | | | | | | | | |
| Gemini 2.5 Flash-Lite (`gemini-2.5-flash-lite`) | | | | | | | | | | | | | |
| Gemini 2.5 Pro, 1M (`gemini-2.5-pro`) | | | | | | | | | | | | | |
| Gemini 2.5 Pro, 64k (`gemini-2.5-pro`) | | | | | | | | | | | | | |
| 针对 Gemini 2.5 Flash (`gemini-2.5-flash`) 进行调优 | | | | | | | | | | | | | |
| 针对 Gemini 2.5 Flash-Lite (`gemini-2.5-flash-lite`) 进行调优 | | | | | | | | | | | | | |
| 针对 Gemini 2.5 Pro (`gemini-2.5-pro`) 进行调优 | | | | | | | | | | | | | |
| Gemini Embeddings (`gemini-embedding-001`) | | | | | | | | | | | | | |
| Gemini Embedding 2 (`gemini-embedding-2`) | | | | | | | | | | | | | |
| Chirp 2：转写 (`chirp_2`) | | | | | | | | | | | | | |
| Chirp 3：转写 (`chirp_3`) | | | | | | | | | | | | | |
| Chirp 3：高清语音 | | | | | | | | | | | | | |
| Chirp 3：即时自定义语音 | | | | | | | | | | | | | |
| Embeddings for Multimodal | | | | | | | | | | | | | |
| Embeddings for Text (004) (`text-embedding-004`) | | | | | | | | | | | | | |
| Embeddings for Text (005) (`text-embedding-005`) | | | | | | | | | | | | | |
| Embeddings for Text（多语言） (`text-multilingual-embedding-002`) | | | | | | | | | | | | | |

### Google Cloud 合作伙伴模型支持

| 模型 | 美国多区域 | 欧盟多区域 | 比利时 (europe-west1) | 荷兰 (europe-west4) | 新加坡 (asia-southeast1) | 台湾 (asia-east1) |
| --- | --- | --- | --- | --- | --- | --- |
| Google Cloud 上的 Anthropic Claude Haiku 5.5 |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 5.5 |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic 的 Claude Sonnet 5.5 |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 5 |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 5 |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Fable 5.2 |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Fable 5.1 |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Fable 5 |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic 的 Claude Haiku 4.5 |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.5（已弃用） |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.8 |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.7 |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Opus 4.6 |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude Sonnet 4.5（已弃用） |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic 的 Claude Sonnet 4.6 |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude 3.5 Haiku（已弃用） |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude 3 Haiku（已弃用） |  |  |  |  |  |  |
| Google Cloud 上的 Anthropic Claude 3.7 Sonnet（已弃用） |  |  |  |  |  |  |
| Codestral 2 |  |  |  |  |  |  |
| Mistral Medium 3 |  |  |  |  |  |  |
| Mistral OCR (25.05) |  |  |  |  |  |  |
| Mistral Small 3.1 (25.03) |  |  |  |  |  |  |

### Google Cloud 开放模型支持

| 模型 | 美国多区域 | 欧盟多区域 | 新加坡 (asia-southeast1) |
| --- | --- | --- | --- |
| DeepSeek-V4.1-Flash |  |  |  |
| DeepSeek-V4.1-Flash-1017 |  |  |  |
| Gemma 4 26B A4B IT |  |  |  |
| GLM 5.2 |  |  |  |
| gpt-oss 120B |  |  |  |
| Llama 4 Maverick 17B-128E（预览版） |  |  |  |
| Llama 4 Scout 17B-16E（预览版） |  |  |  |

## 后续步骤

- 了解 [Google Cloud 区域](https://docs.cloud.google.com/docs/geography-and-regions?hl=zh-cn)。
- 详细了解[各种功能的安全控制措施](../models/security-controls.md)。
- 了解 [Gemini Enterprise Agent Platform 的数据驻留位置](locations.md)。
