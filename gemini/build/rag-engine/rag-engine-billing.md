---
title: "Gemini Enterprise Agent Platform 上的 RAG Engine 结算"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-engine-billing?hl=zh-cn
---

> Gemini Enterprise Agent Platform 上的 RAG 引擎支持 [VPC-SC 安全控制](../../models/security-controls.md)和 CMEK。不支持数据驻留和 AXT 安全控制。

本页面介绍了 Gemini Enterprise Agent Platform 上的 RAG 引擎的定价和结算方式，具体取决于您使用的 Gemini Enterprise Agent Platform 上的 RAG 引擎组件，例如模型、重新排名和向量存储。

如需了解详情，请参阅 [Gemini Enterprise Agent Platform 上的 RAG 引擎概览](rag-overview.md)页面。

## 价格和结算

下表说明了使用 RAG 组件时的结算方式。

| **组件** | **RAG Engine 的结算方式** |
| --- | --- |
| [数据注入](use-data-ingestion.md) | RAG 引擎支持从不同的数据源注入数据。例如，上传本地文件、Cloud Storage 和 Google 云端硬盘。从 RAG 引擎访问这些数据源中的文件是免费的，但这些数据源可能会收取数据传输费用。例如，数据出站流量费用。 |
| [数据转换](fine-tune-rag-transformations.md)（文件解析） | - **默认解析器**：免费。 - **[LLM 解析器](llm-parser.md)**：RAG 引擎使用您指定的 LLM 模型来解析文件，您将直接在项目中查看并支付 LLM 模型费用。 - **[Document AI 布局解析器](layout-parser-integration.md)**：RAG 引擎使用您指定的 Document AI 布局解析器来处理文件，您将直接在项目中查看并支付 Document AI 布局解析器的使用费用。 |
| [数据转换](fine-tune-rag-transformations.md)（文件分块） | 支持免费的固定大小分块。 |
| [嵌入生成](use-embedding-models.md) | RAG 引擎会使用您指定的嵌入模型来编排嵌入生成，您的项目需支付与该模型关联的费用。 如需详细了解价格信息，请参阅[在 Gemini Enterprise Agent Platform 中构建和部署 AI 模型的费用](../../generative-ai/pricing.md)。 |
| 数据索引和检索 | > **注意：**Gemini Enterprise Agent Platform 上的 RAG 引擎使用 Spanner 作为后端，用于执行数据索引和检索操作。使用 Spanner 会产生相关的结算费用。如需了解详情，请参阅 [Spanner 价格](https://docs.cloud.google.com/spanner/pricing?hl=zh-cn)。 RAG 引擎支持以下两个类别的向量数据库来用于向量搜索： - RAG 管理的数据库 - 自带向量数据库 RAG 管理的数据库有以下两个用途： - RAG 管理的数据库会存储 RAG 资源，例如 RAG 语料库和 RAG 文件。文件内容会被排除。 - 根据您的选择，为 Vector Search 提供嵌入索引编制和检索功能。 RAG 管理的数据库使用 Spanner 实例作为后端。 对于您的每个项目，RAG 引擎都会预配一个特定于客户的 Google Cloud 项目，并管理存储在 RAG 引擎中的 RAG 管理的资源，从而以物理方式隔离数据。 如果您选择 `RagManagedDB` 基本层级或规模层级，RAG Engine 会在相应项目中预配 Spanner 企业版实例： - **基本层级**：100 个处理单元，支持备份 - **规模层级**：从 1 个节点（1,000 个处理单元）开始，自动扩缩至最多 10 个节点，支持备份 如果项目中的任何 RAG 语料库选择使用 RAG 托管式数据库进行向量搜索，您将需要为 RAG 托管式 Spanner 实例付费。 RAG 引擎会将 RAG 管理的相应项目产生的 Spanner 费用显示在您的 Google Cloud项目中，以便您可以查看和支付 Spanner 实例费用。 如需详细了解 Spanner 的价格，请参阅 [Spanner 价格](https://docs.cloud.google.com/spanner/pricing?hl=zh-cn)。 |
| [Gemini Enterprise Agent Platform 上的 RAG 引擎的重新排序](retrieval-and-ranking.md) | 以下排名工具在检索后受支持： - **LLM 重新排名器**：RAG 引擎使用您指定的 LLM 模型对检索结果进行重新排名，您将直接在项目中查看并支付 LLM 模型费用。 - **Agent Search on Gemini Enterprise Agent Platform Ranking API**：RAG 引擎使用 Agent Search Ranking API 对检索结果进行重新排名，您将直接在项目中查看并支付 [Ranking API](https://docs.cloud.google.com/generative-ai-app-builder/pricing?hl=zh-cn#ranking_api_pricing) 费用。 |

## 删除 RAG 引擎

以下代码示例演示了如何针对 Google Cloud 控制台、Python 和 REST 删除 RAG 引擎：

- 版本 1 (v1) API [参数](../../reference/rest/v1/projects.locations/updateRagEngineConfig.md)和[代码示例](../../reference/rest/v1/projects.locations/updateRagEngineConfig.md)。
- v1beta1 API [参数](../../reference/rest/v1beta1/projects.locations/updateRagEngineConfig.md)和[代码示例](../../reference/rest/v1beta1/projects.locations/updateRagEngineConfig.md)。

## 后续步骤

- 如需了解如何使用 Vertex AI SDK 运行 Gemini Enterprise Agent Platform 任务上的 RAG 引擎，请参阅 [Python 版 RAG 快速入门](rag-quickstart.md)。
- 如需了解接地，请参阅[接地概览](../../models/grounding/overview.md)。
- 如需详细了解 RAG 的回答，请参阅 [RAG Engine 的检索和生成输出](../../reference/models/rag-output-explained.md)。
- 如需了解 RAG 架构，请参阅：

  - [使用 Agent Platform 和 Vector Search 且支持 RAG 的生成式 AI 应用的基础设施](https://docs.cloud.google.com/architecture/gen-ai-rag-vertex-ai-vector-search?hl=zh-cn)
  - [使用 Agent Platform 和 AlloyDB for PostgreSQL 且支持 RAG 的生成式 AI 应用的基础设施](https://docs.cloud.google.com/architecture/rag-capable-gen-ai-app-using-vertex-ai?hl=zh-cn)。
