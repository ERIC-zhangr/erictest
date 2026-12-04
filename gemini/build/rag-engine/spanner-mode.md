---
title: "管理 Spanner 模式"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/spanner-mode?hl=zh-cn
---

> **预览**
>
>
>
>
> 某些 RAG 功能是预览版，必须遵守 [Google Cloud 服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn)的“非正式版产品使用条款”。正式发布前产品和功能“按原样”提供，可能支持有限，并且对正式发布前产品和功能的更改可能与其他正式发布前版本不兼容。如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)。使用 Gemini Enterprise Agent Platform 上的 Gemini API 即表示您同意生成式 AI 预览版[条款及条件](https://cloud.google.com/trustedtester/aitos?hl=zh-cn)（“预览版条款”）。

> Gemini Enterprise Agent Platform 上的 RAG 引擎支持 [VPC-SC 安全控制](../../models/security-controls.md)和 CMEK。不支持数据驻留和 AXT 安全控制。

在 Spanner 部署模式下，RAG 引擎使用 `RagManagedDb`，这是一种适合企业的全托管式 Google Cloud Spanner 实例，由 Gemini Enterprise Agent Platform 上的 RAG 引擎用于资源存储。（可选）将其用作 RAG 语料库的首选向量数据库。

通过 Spanner，RAG 引擎可提供一致、高可用且高度可伸缩的专用数据库来支持您的应用。如需详细了解 Google Cloud Spanner，请参阅 [Spanner](https://cloud.google.com/spanner?hl=zh-cn)。

## 数据存储区和 Vector Search

无论您选择哪种向量数据库，RAG 引擎都会将 RAG 语料库和 RAG 文件资源元数据存储在 `RagManagedDb` 中。向量数据库仅用于存储和检索嵌入。除了资源存储之外，`RagManagedDb` 还可用于存储和管理文档的向量表示形式。然后，向量数据库会根据文档与给定查询的语义相似度检索相关文档。

## 可用层级

RAG 引擎提供两个层级供您选择，让您可以根据用量和性能要求扩缩 `RagManagedDb` 实例。您还可以使用它来删除第三层级的 RAG Engine 数据。

层级是 `RagEngineConfig` 资源中提供的项目级设置，会影响使用 `RagManagedDb` 的 RAG 语料库。`RagEngineConfig` 中提供以下层级：

- **规模层级：**此层级提供生产规模的性能以及自动扩缩功能。它适合拥有大量数据或对性能要求较高的工作负载的客户。在内部，此层级会将 Spanner 实例设置为自动扩缩配置，其中节点数下限为 1 个（1,000 个处理单元），节点数上限为 10 个（10,000 个处理单元）。
- **基本层级（默认）：**此层级具有成本效益，计算层级较低，可能适用于以下部分情况：

  - 实验对象为 `RagManagedDb`
  - 数据规模较小
  - 对延迟不敏感的工作负载
  - 仅将 RAG 引擎与其他向量数据库搭配使用

为了提供基本层级，`RagManagedDb` 会将底层 Spanner 实例设置为 100 个处理单元（相当于 0.1 个节点）的固定配置。

- **未预配层级：**此层级会删除 `RagManagedDb` 及其底层 Spanner 实例。“未预配”层级会停用 RAG Engine 服务，并删除此服务中保存的数据，无论您的 `RagCorpora` 使用的是哪种向量数据库。这会停止对该服务计费。如需详细了解结算，请参阅 [Gemini Enterprise Agent Platform 上的 RAG 引擎结算](rag-engine-billing.md)。

数据删除后，将无法恢复。如需再次开始使用 RAG Engine，您必须通过调用 `UpdateRagEngineConfig` API 来更新层级，或将模式切换为无服务器。

## 管理层级

如需读取和更新层级，请使用 `GetRagEngineConfig` 和 `UpdateRagEngineConfig` API。如需查看有关如何使用这些 API 的代码示例，请参阅[在模式之间切换](switching-modes.md)页面。
