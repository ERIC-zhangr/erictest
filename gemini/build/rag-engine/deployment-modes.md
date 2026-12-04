---
title: "Gemini Enterprise Agent Platform 上 RAG 引擎中的部署模式"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/deployment-modes?hl=zh-cn
---

> **预览**
>
>
>
>
> 某些 RAG 功能是预览版，必须遵守 [Google Cloud 服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn)的“非正式版产品使用条款”。正式发布前产品和功能“按原样”提供，可能支持有限，并且对正式发布前产品和功能的更改可能与其他正式发布前版本不兼容。如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)。使用 Gemini Enterprise Agent Platform 上的 Gemini API 即表示您同意生成式 AI 预览版[条款及条件](https://cloud.google.com/trustedtester/aitos?hl=zh-cn)（“预览版条款”）。

> Gemini Enterprise Agent Platform 上的 RAG 引擎支持 [VPC-SC 安全控制](../../models/security-controls.md)和 CMEK。不支持数据驻留和 AXT 安全控制。

Gemini Enterprise Agent Platform 上的 RAG Engine 提供不同的部署模式，用于运行 RAG 实例。您选择的部署模式决定了数据的存储位置、存储空间如何随着数据增长而扩缩，以及您需要进行何种程度的基础设施管理。了解这些模式的运作方式后，您就可以为项目选择合适的模式，在简单性、可伸缩性和成本之间取得平衡。

RAG 引擎提供两种部署模式：无服务器模式和 Spanner 模式。您可以在这两种模式之间无缝切换。每个模式中的数据都与其他模式中的数据保持隔离。

## 可用的部署模式

在本部分中，我们将讨论 RAG Engine 的两种部署模式：

### 无服务器模式

刚开始使用 RAG 引擎时，建议使用无服务器模式，这是最经济实惠的方式。它提供全代管式、全球规模的企业级数据库，可抽象化所有数据库预配和伸缩。

- **最适合**：大多数用户、快速上手以及无缝伸缩，无需管理基础设施配置。
- **主要特点**：无需管理层级。它会自动使用 RAG 托管式 Vector Search 作为默认向量数据库，提供开箱即用的简化 RAG 体验。

> **注意：**无服务器模式不支持客户管理的加密密钥 (CMEK)。

在无服务器模式下，RAG 管理的数据库用于管理 RAG 经营活动和存储 RAG 资源。这些资源包括（但不限于）`RagCorpus`、`RagFiles`、`RagMetadata`、`DataSchema` 等。但它不能再用于嵌入索引和 Vector Search。

用户始终需要单独选择其他向量数据库。在无服务器模式下，RAG 引擎默认会在您的项目中预配 Vector Search 2.0 集合，用于嵌入索引编制和向量搜索。与 Spanner 模式相比，在项目中预配 Vector Search 2.0 可让您全面了解和控制向量数据库的使用情况和费用。如需详细比较，请参阅 [Spanner 模式与无服务器模式](deployment-modes.md#spanner_mode_versus_serverless_mode)部分。

### Spanner 模式

Spanner 模式会分配专用的 Spanner 基础架构，专门作为 RAG 引擎部署的基础。它专为需要特定合规性功能（例如 CMEK）或专用、隔离数据库实例的工作负载而设计。如果未明确选择模式，系统会默认分配 Spanner 模式。

使用 Spanner 模式时，您必须选择一个性能层级来管理基础架构：

- **基本层级（默认）：**一个固定的、经济实惠的低计算层级，适用于实验、小数据量或对延迟不敏感的工作负载。
- **规模层级：**提供生产规模的性能以及自动扩缩功能。它适用于拥有大量数据或对性能要求较高的工作负载的客户。

## 数据隔离和切换模式

只要当前部署模式下没有正在进行的操作，RAG Engine 就允许您切换项目的部署模式。您可以在这两种模式下都拥有数据。不过，一次只能有一种模式处于活跃状态，并且数据在部署模式之间严格隔离。

为了便于理解，您可以想象您的项目有两个完全独立的后端。您创建的资源（语料库、导入和上传的文件以及解析的嵌入）会永久绑定到创建时处于活跃状态的部署模式。任何直接或通过 Gemini 发出的检索请求也将仅限于当前部署模式下的语料库和文件。在这两种模式之间切换不会迁移数据，也不会删除其他模式中的数据。

![一个流程图，展示了 RAG Engine 如何处理部署模式。统一 API 会将请求路由到包含 RagCorpus A 和 B 的活跃无服务器模式后端，或包含 RagCorpus C 的非活跃 Spanner 模式后端。这表明，当相应模式处于非活动状态时，数据会被严格隔离和隐藏。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/rag-engine-deployment-modes.png?hl=zh-cn)

如上图所示：

- **统一 API**：您可以使用完全相同的 Agent Platform RAG API 来创建和管理资源。该 API 会自动将您的请求路由到与您的有效部署模式关联的后端。
- **可见性**：如果无服务器模式处于活跃状态，您的应用只能看到 RagCorpus A 和 B 并与之交互。在 Spanner 模式下创建的 RagCorpus C 仍会安全存储，但会完全隐藏，并且您的应用无法访问，直到您将项目的模式切换回 Spanner。
- **不会丢失数据**：切换模式不会删除您的数据。它只是更改了 API 所查看的“后端”。

## 管理部署模式

部署模式是一项项目级设置。您可以使用 `GetRagEngineConfig` 和 `UpdateRagEngineConfig` API 查看或更改当前模式。如需详细了解如何在部署模式之间切换以及如何为 Spanner 模式选择合适的层级，请参阅[在模式之间切换](switching-modes.md)页面。

## 删除数据并停止计费

由于数据在不同模式之间是隔离的，因此清理资源和停止结算的流程会因数据所在的位置而略有不同。

- **如需删除无服务器数据：**请确保您的活跃模式已设置为“无服务器”。调用 `ListRagCorpora` API 查看您的资源，然后使用 `DeleteRagCorpus` API 手动删除每个语料库。
- **删除 Spanner 数据（取消预配）：**确保您的活跃模式设置为 Spanner。更新 `RagEngineConfig` 并将 Spanner 层级设置为 `Unprovisioned`。此操作会立即删除您的专用 Spanner 实例以及其中保存的所有 RAG 数据，并停止 Spanner 模式的所有相关结算。注意：使用未预配层级删除的数据无法恢复。

## Spanner 模式与无服务器模式

| 功能 | 无服务器模式 | Spanner 模式 |
| --- | --- | --- |
| 费用 | - 免费用于资源管理和编排。 - 向量数据库根据用户选择直接计费。 | - 价格取决于所选层级。包括资源管理和编排。 - 对于选择 `RagManagedDb` 作为向量数据库的所有语料库，向量数据库费用均由 Google 承担。 - 对于其余语料库，向量数据库会根据用户选择的数据库直接计费。 |
| 扩缩 | 全托管式自动扩缩 | 需要配置层级选择，但确实提供了自动扩缩层级。 |
| 隔离 | 存储空间未隔离 | 提供存储和性能隔离。 |
| CMEK | 目前没有 CMEK | 提供 CMEK 支持 |
| VPC 安全控制措施 | 支持 | 支持 |
| 支持的向量数据库 | - `Managed Vector Search 2.0`（默认） - Pinecone - Weaviate | - `RagManagedDb`（默认） - Managed Vector Search 2.0 - Vector Search 1.0 - Pinecone - Weaviate |

## 后续步骤

- 如需开始使用 RAG Engine，请参阅 [RAG 快速入门](rag-quickstart.md)。
- 如需更改部署模式或更新 Spanner 模式的层级，请参阅[在模式之间切换](switching-modes.md)。
- 如需删除 Spanner 实例，请参阅[更新为未预配层级](switching-modes.md#update-spanner-tier)。
- 如需详细了解 Spanner 模式，请参阅[管理 Spanner 模式](spanner-mode.md)。
- 如需详细了解无服务器模式，请参阅[无服务器模式](serverless-mode.md)。
- 如需了解价格，请参阅 [Gemini Enterprise Agent Platform 上的 RAG 引擎结算](rag-engine-billing.md)。
