---
title: "无服务器模式"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/serverless-mode?hl=zh-cn
---

> **预览**
>
>
>
>
> 某些 RAG 功能是预览版，必须遵守 [Google Cloud 服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn)的“非正式版产品使用条款”。正式发布前产品和功能“按原样”提供，可能支持有限，并且对正式发布前产品和功能的更改可能与其他正式发布前版本不兼容。如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)。使用 Gemini Enterprise Agent Platform 上的 Gemini API 即表示您同意生成式 AI 预览版[条款及条件](https://cloud.google.com/trustedtester/aitos?hl=zh-cn)（“预览版条款”）。

> Gemini Enterprise Agent Platform 上的 RAG 引擎支持 [VPC-SC 安全控制](../../models/security-controls.md)和 CMEK。不支持数据驻留和 AXT 安全控制。

刚开始使用 RAG 引擎时，建议使用无服务器模式。它提供高度可伸缩的全托管式数据库来支持您的 RAG 引擎资源，无需预配或管理任何基础设施配置，省心省力。它可让您快速上手，适合大多数用户，包括企业级用户。

无服务器模式是一项预览版功能，仅在 `us-central1` 中提供。该功能面向所有人开放，无需加入任何许可清单。

在无服务器模式下，RAG 引擎 CUJ 与 Spanner 模式下的 CUJ 保持一致，但存在以下主要差异：

1. 使用无服务器模式时，`RagManagedDb` 不可作为向量数据库选项。取而代之的是，新的默认向量数据库是全托管式且高度可伸缩的 `RagManagedVertexVectorSearch`。如需详细了解此向量数据库，请参阅[将 Vector Search 2.0 与 RAG 搭配使用](use-rag-managed-vertex-ai-vector-search.md)。
2. 无服务器模式不支持客户管理的加密密钥 (CMEK)。

## 切换到无服务器模式

如需切换到无服务器模式作为您的部署模式，请参阅[切换模式](switching-modes.md)页面。

## 删除您的数据

如需从无服务器部署模式中删除数据，请按照以下步骤操作：

1. 确保您的活跃模式设置为“无服务器”。
2. 调用 `ListRagCorpora` API 以查看此模式下的资源，
3. 使用 `DeleteRagCorpus` API 删除每个语料库。

## 价格

使用无服务器部署模式不会产生额外费用。不过，如果您有处于有效状态的 Spanner 模式，则可能仍需为此付费。此外，您可能还需要为在 RAG Engine 上选择的模型、重新排序和向量存储付费。如需了解详情，请参阅 [Gemini Enterprise Agent Platform 上的 RAG 引擎结算](rag-engine-billing.md)页面。
