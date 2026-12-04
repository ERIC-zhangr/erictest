---
title: "Gemini Enterprise Agent Platform 上的 Feature Store 简介"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/overview?hl=zh-cn
---

Gemini Enterprise Agent Platform 上的 Feature Store 是一项代管式云原生特征存储服务，它是 Gemini Enterprise Agent Platform 不可或缺的一部分。它允许您在 BigQuery 表或视图中管理特征数据，从而简化了机器学习特征管理和在线传送流程。然后，您可以直接从 BigQuery 数据源在线传送特征。

Agent Platform Feature Store 预配了资源，让您通过指定特征数据源即可设置在线传送。然后，它充当接入 BigQuery 数据源的元数据层，直接从 BigQuery 传送最新的特征值，以便以低延迟方式进行在线预测。

在 Agent Platform Feature Store 中，包含特征数据的 BigQuery 表或视图共同形成离线存储区。您可以在离线存储区中维护特征值，包括历史特征数据。由于所有特征数据都在 BigQuery 中维护，因此 Agent Platform Feature Store 不需要单独在 Gemini Enterprise Agent Platform 中预配离线存储区。此外，如果要使用离线存储区中的数据来训练机器学习模型，则可以使用 BigQuery 中的 API 和功能来导出或提取数据。

使用 Agent Platform Feature Store 设置和开始在线传送的工作流总结如下：

1. 在 BigQuery 中准备数据源。
2. 可选：通过创建特征组和特征来注册数据源。
3. 设置在线存储区和特征视图资源，以将特征数据源与在线服务集群连接起来。
4. 从特征视图在线传送最新特征值。

## Agent Platform Feature Store 数据模型和资源

本部分介绍与 Agent Platform Feature Store 的以下方面相关的数据模型和资源：

- [在 BigQuery 中准备数据源](../../../index.md#data_source_prep)
- [设置特征注册表](../../../index.md#feature_registry_setup)
- [设置在线传送](../../../index.md#online_serving_setup)
- [在线传送](../../../index.md#online_serving)

### 在 BigQuery 中准备数据源

在在线传送期间，Agent Platform Feature Store 会使用来自 BigQuery 数据源的特征数据。在设置特征注册表或在线传送资源之前，您必须将特征数据存储在一个或多个 BigQuery 表或视图中。

在 BigQuery 表或视图中，每一列表示一个特征。每行包含与唯一 ID 对应的特征值。如需详细了解如何在 BigQuery 中准备特征数据，请参阅[准备数据源](prepare-data-source.md)。

例如，在图 1 中，BigQuery 表包含以下列：

- **`f1` 和 `f2`**：特征列。
- **`entity_id`**：包含用于标识每项特征记录的唯一 ID 的 ID 列。
- **`feature_timestamp`**：时间戳列。

![包含采用时序格式的 f1 和 f2 特征的特征视图。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/images/sample-source-table-bq.png?hl=zh-cn)

**图 1.** BigQuery 数据源示例。

由于您在 BigQuery（而不是 Gemini Enterprise Agent Platform）中准备数据源，因此在此阶段无需创建任何 Gemini Enterprise Agent Platform 资源。

### 设置特征注册表

在 BigQuery 中准备好数据源后，您可以在特征注册表中注册这些数据源（包括特定特征列）。

注册特征是可选操作。即使您没有将 BigQuery 数据源添加到特征注册表，也可以在线传送特征。但在以下情况下，注册特征是有利的：

- 您的数据包含同一实体 ID 的多个实例，您需要通过时间戳列准备时序格式的数据。注册特征时，Agent Platform Feature Store 会查找时间戳，并仅传送最新的特征值。
- 您希望从数据源注册特定的特征列。
- 您希望聚合来自多个数据源的特定列以定义特征视图实例。
- 您希望监控特征统计信息并检测特征漂移。

> **注意**：如果您选择不注册特征，则必须确保每行的 `ID` 列中都包含唯一值。如需了解详情，请参阅[数据源准备准则](prepare-data-source.md#guidelines)。

特征注册表中包含两种类型的 Agent Platform Feature Store 资源：

- [用于特征数据的特征注册表资源](../../../index.md#feature_registry_resources)
- [用于特征监控的特征注册表资源](../../../index.md#feature_registry_resources_monitoring)

#### 用于特征数据的特征注册表资源

如需在特征注册表中注册特征数据，您需要创建以下 Agent Platform Feature Store 资源：

- **特征组** ([`FeatureGroup`](../../../reference/rest/v1/projects.locations.featureGroups.md#resource:-featuregroup))：`FeatureGroup` 资源与特定 BigQuery 源表或视图相关联。它代表特征列的逻辑分组，这些特征列由 `Feature` 资源表示。特征组还包含一个或多个实体 ID 列，用于标识特征记录。如果特征数据采用时序格式，则特征组还必须包含时间戳列。如需了解如何创建特征组，请参阅[创建特征组](create-featuregroup.md)。
- **特征** ([`Feature`](../../../reference/rest/v1/projects.locations.featureGroups.features.md#resource:-feature))：`Feature` 资源代表一个特定列，其中包含特征数据源中与该资源的父 `FeatureGroup` 资源关联的特征值。如需了解如何在特征组中创建特征，请参阅[创建特征](create-feature.md)。

例如，图 2 展示了一个特征组（包括特征列 `f1` 和 `f2`），这两个特征列源自与该特征组关联的 BigQuery 表。BigQuery 数据源包含四个特征列，两列聚合形成了特征组。 特征组还包含实体 ID 列和特征时间戳列。

![包含采用时序格式的 f1 和 f2 特征的特征组。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/images/sample-source-table-fg.png?hl=zh-cn)

**图 2.** 包含源自 BigQuery 数据源的两个 `Feature` 列的 `FeatureGroup` 示例。

#### 用于特征监控的特征注册表资源

借助特征监控资源，您可以监控使用 `FeatureGroup` 和 `Feature` 资源注册的特征数据。您可以创建以下与特征监控相关的资源：

- **特征监控器** ([`FeatureMonitor`](../../../reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.md#FeatureMonitor))：`FeatureMonitor` 资源与 `FeatureGroup` 资源以及该特征组中的一个或多个特征相关联。它指定了监控时间表。您可以创建多个特征监控器资源，以便为特征组中的同一组特征设置不同的监控时间表。例如，如果特征 `f1` 和 `f2` 每小时更新一次，但特征 `f3` 和 `f4` 每天更新一次，您可以创建两个特征监控资源来高效监控这些特征：

  - 特征监控器 `fm1`，每小时对特征 `f1` 和 `f2` 运行一次监控作业。
  - 特征监控器 `fm2`，每天对特征 `f3` 和 `f4` 运行监控作业。

- **特征监控作业** ([`FeatureMonitorJob`](../../../reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs.md#FeatureMonitorJob))：`FeatureMonitorJob` 资源包含在运行特征监控作业时检索到的特征统计信息和信息。它还可以包含在特征数据中检测到的异常（例如特征漂移）的相关信息。

如需详细了解如何创建特征监控资源，请参阅[监控特征是否存在异常](monitor-features.md)。

### 设置在线传送

如需传送特征以进行在线预测，您必须定义和配置至少一个在线传送集群，并将其与特征数据源或特征注册表资源关联。在 Agent Platform Feature Store 中，在线传送集群称为“在线存储区”实例。在线存储区实例可以包含多个*特征视图*实例，其中每个特征视图都与特征数据源相关联。

#### 在线传送资源

如需设置在线传送，您必须创建以下 Agent Platform Feature Store 资源：

- **在线存储区** ([`FeatureOnlineStore`](../../../reference/rest/v1/projects.locations.featureOnlineStores.md#resource:-featureOnlineStore))：[`FeatureOnlineStore`](../../../reference/rest/v1/projects.locations.featureOnlineStores.md#resource:-featureOnlineStore) 资源代表在线传送集群实例，包含在线传送配置，例如在线传送节点的数量。在线存储区实例未指定特征数据的来源，但包含 `FeatureView` 资源，该资源用于指定 BigQuery 或特征注册表中的特征数据源。如需了解如何创建在线存储区实例，请参阅[创建在线存储区实例](create-onlinestore.md)。
- **特征视图** ([`FeatureView`](../../../reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md#resource:-featureView))：[`FeatureView`](../../../reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md#resource:-featureView) 资源是在线存储区实例中特征的逻辑集合。创建特征视图时，您可以通过以下任一方式指定特征数据源的位置：

  如需了解如何在在线存储区中创建特征视图实例，请参阅[创建特征视图](create-featureview.md)。

  - 与特征注册表中的一个或多个特征组和特征相关联。特征组指定 BigQuery 数据源的位置。特征组中的特征指向该数据源中的特定特征列。
  - 或者，关联 BigQuery 源表或视图。

例如，图 3 说明了包含特征列 `f2` 和 `f4` 的特征视图，这些特征列源自与 BigQuery 表关联的两个单独特征组。

![包含源自两个特征组的特征 f2 和 f4 的特征视图。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/images/sample-source-table-fv.png?hl=zh-cn)

**图 3.** 包含两个单独特征组中的特征的 `FeatureView` 示例。

### 在线传送

Agent Platform Feature Store 提供了以下类型的在线传送进行实时在线预测：

- **Cloud Bigtable 在线传送**适用于传送大量数据（TB 级数据）。Bigtable 在线传送不支持[嵌入](overview.md#embedding)。如果您需要传送频繁更新的大量数据，并且不需要传送嵌入，请使用 Bigtable 在线传送。
- **优化的在线传送（[已弃用](https://docs.cloud.google.com/vertex-ai/docs/deprecations?hl=zh-cn)）**可让您以超低延迟在线传送特征。优化的在线传送还支持嵌入管理。

  如需使用优化的在线传送，您需要配置公共端点或专用 Private Service Connect 端点。

如需了解如何在设置特征后在 Agent Platform Feature Store 中设置在线传送，请参阅[在线传送类型](online-serving-types.md)。

## 用于批量预测或模型训练的离线传送

由于您无需将特征数据从 BigQuery 复制或导入到 Gemini Enterprise Agent Platform 中单独的离线存储区，因此可以使用 BigQuery 的数据管理和导出功能执行以下操作：

- 查询特征数据，包括[某个时间点的历史数据](https://docs.cloud.google.com/bigquery/docs/access-historical-data?hl=zh-cn#query_data_at_a_point_in_time)。
- [预处理](https://docs.cloud.google.com/bigquery/docs/preprocess-overview?hl=zh-cn)和[导出](https://docs.cloud.google.com/bigquery/docs/exporting-data?hl=zh-cn)特征数据，以进行模型训练和批量预测。

如需详细了解如何使用 BigQuery 进行机器学习，请参阅 [BigQuery ML 简介](https://docs.cloud.google.com/bigquery/docs/bqml-introduction?hl=zh-cn)。

## Agent Platform Feature Store 术语

### 与特征工程相关的术语

##### **特征工程**

- 特征工程是指将原始机器学习 (ML) 数据转换为可用于训练机器学习模型或进行推理的特征的过程。

##### **特征**

- 在机器学习 (ML) 中，特征是指实例或实体（用作训练机器学习模型或进行推理的输入）的特点或属性。

##### **特征值**

- 特征值对应于实例或实体的特征（属性）的实际可衡量值。唯一实体的特征值集合表示与该实体对应的特征记录。

##### **特征时间戳**

- 特征时间戳指示实体的特定特征记录中一组特征值的生成时间。

##### **特征记录**

- 特征记录是所有特征值的聚合，用于描述特定时间点的唯一实体属性。

### 与特征注册表相关的术语

##### **特征注册表**

- 特征注册表是一个中央界面，用于记录您要用于在线推理的特征数据源。  如需了解详情，请参阅[特征注册表设置](https://cloud.google.com/vertex-ai/docs/featurestore/latest/overview?hl=zh-cn#feature_registry_setup)。

##### **特征组**

- 特征组是指与包含特征数据的 BigQuery 源表或视图对应的特征注册表资源。特征视图可能包含特征，可视作数据源中特征列的逻辑分组。

### 与特征传送相关的术语

##### **特征传送**

- 特征传送是导出或提取存储特征值以用于训练或推理的过程。在 Vertex AI 中，有两种类型的特征传送：在线传送和离线传送。在线传送检索部分特征数据源的最新特征值来进行在线推理。离线或批量传送则是导出大量特征数据（包括历史数据）进行离线处理，例如机器学习模型训练。

##### **离线存储区**

- 离线存储区是存储近期和历史特征数据的存储设施，通常用于训练机器学习模型。离线存储区还包含最新的特征值，可用于在线推理。

##### **在线存储区**

- 在特征管理中，在线存储区是存储用于在线推理的最新特征值的存储设施。

##### **特征视图**

- 特征视图是从 BigQuery 数据源具体化为在线存储区实例的特征的逻辑集合。特征视图会存储并定期刷新客户的特征数据，这些数据会定期从 BigQuery 源刷新。特征视图通过与特征注册表资源关联来与特征数据存储空间关联或直接与其关联。

## 位置限制条件

所有 Agent Platform Feature Store 资源都必须与 BigQuery 数据源位于同一区域或多区域位置。例如，如果特征数据源位于 `us-central1`，则您只能在 `us-central1` 或 `US` 多区域位置创建 `FeatureOnlineStore` 实例。

> **注意**：不支持使用双区域存储桶中的源数据。

### 特征标签

您可以在创建资源期间或之后为资源添加标签。如需详细了解如何为现有 Agent Platform Feature Store 资源添加标签，请参阅[更新标签](feature-labels.md)。

### 资源版本元数据

Agent Platform Feature Store 仅支持特征的版本 `0`。

## 特征监控

借助 Agent Platform Feature Store，您可以设置特征监控，以检索特征统计信息并检测特征数据中的异常。您可以设置监控时间表以定期运行监控作业，也可以手动运行监控作业。如需详细了解如何设置特征监控和运行特征监控作业，请参阅[监控特征是否存在异常](monitor-features.md)。

## 嵌入管理和矢量检索

> Gemini Enterprise Agent Platform Feature Store 优化在线传送功能已弃用。
>  自 2026 年 5 月 17 日起，我们将不再添加新功能，仅提供关键补丁。2027 年 2 月 17 日，该功能将完全停用，API 将不再可用。
>
>
>
>
> 如需缩短延迟时间并优化费用，请迁移到 [Bigtable 在线传送](online-serving-types.md#bigtable_serving)。
>  如需高效存储和提供嵌入，请使用专用的 [Vector Search](../../../build/vector-search/overview.md)。

Agent Platform Feature Store 中的优化在线传送支持嵌入管理。您可以将嵌入作为常规 `double` 数组存储在 BigQuery 中。使用 Agent Platform Feature Store 的嵌入管理功能，您可以执行向量相似度搜索，以检索作为指定实体或嵌入值的近似最近邻的实体。

如需在 Agent Platform Feature Store 中使用嵌入管理，您需要执行以下操作：

- 通过添加 `embedding` 列，设置 BigQuery 数据源以支持嵌入。（可选）添加过滤和数量上限列。如需了解详情，请参阅[数据源准备准则](prepare-data-source.md#guidelines)。
- [为优化在线传送创建在线存储区实例](create-onlinestore.md#create_fos_optimized)。
- 在创建特征视图时指定 `embedding` 列。如需详细了解如何创建支持嵌入的特征视图，请参阅[为特征视图配置矢量检索](create-featureview.md#configure-vectorretrieval)。

如需了解如何在 Agent Platform Feature Store 中执行向量相似度搜索，请参阅[对实体执行向量搜索](embeddings-search.md)。

## 数据保留

Agent Platform Feature Store 根据与数据源中的特征值关联的时间戳，保留唯一 ID 的最新特征值。在线存储区中没有数据保留限制。

由于离线存储区由 BigQuery 预配，因此 BigQuery 中的数据保留限制或配额可能适用于特征数据源，包括历史特征值。[详细了解 BigQuery 中的配额和限制](https://docs.cloud.google.com/bigquery/quotas?hl=zh-cn)。

## 配额和限制

Agent Platform Feature Store 实施配额和限制，以帮助您通过设置用量限额来管理资源，并通过避免意外的用量激增来保护Google Cloud 用户群体。如需高效地使用 Agent Platform Feature Store 资源而不会达到这些限制，请查看 [Agent Platform Feature Store 配额和限制](../../quotas.md#feature_store)。

## 价格

如需了解 Agent Platform Feature Store 的资源用量价格，请参阅 [Agent Platform Feature Store 价格](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing?hl=zh-cn#agent-platform-feature-store)。

## 笔记本教程

通过以下示例和教程详细了解 Gemini Enterprise Agent Platform 上的 Feature Store。

### 使用 Vertex AI Feature Store Bigtable 在线传送对 BigQuery 数据进行在线特征传送和提取

| ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/featurestore/images/icon-vertex.png?hl=zh-cn) | 在本教程中，您将了解如何使用 Vertex AI Feature Store 中的 Bigtable 在线传送对 BigQuery 中的特征值进行在线传送和提取。 [在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/online_feature_serving_and_fetching_bigquery_data_with_feature_store_bigtable.ipynb?hl=zh-cn) \| [在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ffeature_store%2Fonline_feature_serving_and_fetching_bigquery_data_with_feature_store_bigtable.ipynb?hl=zh-cn) \| [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/online_feature_serving_and_fetching_bigquery_data_with_feature_store_bigtable.ipynb) |
| --- | --- |

### 使用 Vertex AI Feature Store 对 BigQuery 数据进行在线特征传送和向量检索

| ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/featurestore/images/icon-vertex.png?hl=zh-cn) | 在本教程中，您将了解如何使用 Vertex AI Feature Store 对 BigQuery 中的特征值进行在线传送和向量检索。 [在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/online_feature_serving_and_vector_retrieval_bigquery_data_with_feature_store.ipynb?hl=zh-cn) \| [在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ffeature_store%2Fonline_feature_serving_and_vector_retrieval_bigquery_data_with_feature_store.ipynb?hl=zh-cn) \| [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/online_feature_serving_and_vector_retrieval_bigquery_data_with_feature_store.ipynb) |
| --- | --- |

### Vertex AI Feature Store 特征视图服务代理

| ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/featurestore/images/icon-vertex.png?hl=zh-cn) | 在本教程中，您将了解如何启用特征视图服务代理，并为每个特征视图授予对所使用的特定源数据的访问权限。 [在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/vertex_ai_feature_store_feature_view_service_agents.ipynb?hl=zh-cn) \| [在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ffeature_store%2Fvertex_ai_feature_store_feature_view_service_agents.ipynb?hl=zh-cn) \| [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/vertex_ai_feature_store_feature_view_service_agents.ipynb) |
| --- | --- |

### 基于 Vertex AI Feature Store 的 LLM 接地教程

| ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/featurestore/images/icon-vertex.png?hl=zh-cn) | 在本教程中，您将了解如何对用户提供的数据进行分块，然后使用具有嵌入生成功能的大语言模型 (LLM) 为每个分块生成嵌入向量。随后可以将生成的嵌入向量数据集加载到 Vertex AI Feature Store 中，以实现快速特征检索和高效在线传送。 [在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/vertex_ai_feature_store_based_llm_grounding_tutorial.ipynb?hl=zh-cn) \| [在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ffeature_store%2Fvertex_ai_feature_store_based_llm_grounding_tutorial.ipynb?hl=zh-cn) \| [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/vertex_ai_feature_store_based_llm_grounding_tutorial.ipynb) |
| --- | --- |

### 使用 Vertex AI Feature Store 和 BigQuery 构建生成式 AI RAG 应用

| ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/featurestore/images/icon-vertex.png?hl=zh-cn) | 在本教程中，您将了解如何使用 BigQuery Vector Search 和 Vertex AI Feature Store 为生成式 AI 应用构建低延迟向量搜索系统。 [在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/use-cases/retrieval-augmented-generation/rag_qna_with_bq_and_featurestore.ipynb?hl=zh-cn) \| [在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fuse-cases%2Fretrieval-augmented-generation%2Frag_qna_with_bq_and_featurestore.ipynb?hl=zh-cn) \| [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/use-cases/retrieval-augmented-generation/rag_qna_with_bq_and_featurestore.ipynb) |
| --- | --- |

### 在 Vertex AI Feature Store 中配置 IAM 政策

| ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/featurestore/images/icon-vertex.png?hl=zh-cn) | 在本教程中，您将了解如何配置 IAM 政策以控制对 Vertex AI Feature Store 中存储的资源和数据的访问权限。 [在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/vertex_ai_feature_store_iam_policy.ipynb?hl=zh-cn) \| [在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ffeature_store%2Fvertex_ai_feature_store_iam_policy.ipynb?hl=zh-cn) \| [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/vertex_ai_feature_store_iam_policy.ipynb) |
| --- | --- |

## 后续步骤

- 了解如何[在 BigQuery 中设置数据](prepare-data-source.md)。
- 了解如何创建[特征组](create-featuregroup.md)和[特征](create-feature.md)。
- 了解如何[创建在线存储区实例](create-onlinestore.md)。
