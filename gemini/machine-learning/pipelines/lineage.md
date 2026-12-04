---
title: "跟踪流水线工件的沿袭"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/lineage?hl=zh-cn
---

使用 Agent Platform Pipelines 创建的每个流水线运行都有多个关联的制品和参数，例如模型、数据集、流水线模板和组件。流水线制品的沿袭包括促使其创建的各种因素，以及从制品派生的制品和元数据。例如，模型的沿袭可包括以下各项：

- 用于创建模型的训练、测试和评估数据。
- 模型训练期间使用的超参数。
- 在训练和评估过程中记录的元数据，例如模型的准确率。
- 源自该模型的制品，例如批量预测的结果。

您可以使用此元数据来帮助回答诸如以下问题：

- 为什么某些流水线运行会产生特别准确的模型？
- 哪次流水线运行产生的模型最准确，以及使用了哪些超参数来训练模型？
- 根据流水线中的步骤，您或许可以回答系统治理问题。例如，您可以使用元数据来确定在给定时间点生产环境中的模型的版本。

如需查看和分析流水线制品沿袭，您可以使用 Vertex ML Metadata 或 Knowledge Catalog。

下表概述了 Vertex ML Metadata 与 Knowledge Catalog 之间的区别：

| 功能 | Vertex ML Metadata | Knowledge Catalog |
| --- | --- | --- |
| 捕获的流水线元数据类型 | 流水线运行生成的所有输入和输出制品。 | 可以映射到 Knowledge Catalog 支持的完全限定名称 (FQN) 的输入和输出制品（通常使用 Google Cloud 流水线组件）。 |
| 地理位置 | 单区域读取。 | 全局读取，即跨多个区域。 |
| 项目 | 单项目读取。 | 跨多个项目的组织级读取。 |
| 集成服务 | 与 Agent Platform Pipelines、Gemini Enterprise Agent Platform Experiments、Gemini Enterprise Agent Platform Model Registry 和 Datasets 集成。 | 与多种 Google Cloud 产品集成，例如 Gemini Enterprise Agent Platform、BigQuery、Managed Service for Apache Airflow 和 Managed Service for Apache Spark。 |
| 选择启用？ | 不，始终开启。 | 通过启用 Data Lineage API，按项目选择启用。 |

## 将 Vertex ML Metadata 制品映射到 Knowledge Catalog

如需将 Vertex ML Metadata 制品映射到 Knowledge Catalog 中的 FQN，您需要执行以下操作：

- 在创建 Agent Platform 模型和托管式数据集时使用 Google Cloud 流水线组件。
- 在 `metadata` 字段中指定模型或托管式数据集资源名称时，使用自定义架构标题（`google.VertexDataset` 或 `google.VertexModel`），如以下示例所示：

```
{
  "name": "projects/example-project/locations/us-central1/metadataStores/default/artifacts/example-artifact",
  "displayName": "My dataset",
  "uri": "https://us-central1-aiplatform.googleapis.com/v1/projects/example-project/locations/us-central1/datasets/example-dataset",
   ...
  "schemaTitle": "google.VertexDataset",
  "schemaVersion": "0.0.1",
  "metadata": {
    "resourceName": "projects/example-project/locations/us-central1/datasets/example-dataset"
  }
}
```

## 使用 Vertex ML Metadata 分析流水线制品的沿袭

使用 Agent Platform Pipelines 运行流水线时，使用 Vertex ML Metadata 存储流水线运行的制品和参数。通过 Vertex ML Metadata，您可以降低跟踪流水线元数据的难度来轻松分析流水线工件的沿袭。

如果您刚开始接触 Vertex ML Metadata，请阅读 [Vertex ML Metadata 简介](../ml-metadata/introduction.md)。

> 如需查看有关如何分析在 Agent Platform Pipelines 执行过程中生成的制品和元数据的分步教程，请参阅[将 Vertex ML Metadata 与 Agent Platform Pipelines 搭配使用](https://codelabs.developers.google.com/vertex-mlmd-pipelines?hl=zh-cn#0) Codelab。

按照以下说明查看使用 Vertex ML Metadata 的流水线制品的沿袭图表：

1. 在 Google Cloud 控制台的 Gemini Enterprise Agent Platform 部分中，前往**元数据**页面。

   [转到元数据](https://console.cloud.google.com/agent-platform/metadata?hl=zh-cn)

   “元数据”页面列出了已在**默认**元数据存储区中创建的工件。
2. 在**区域**下拉列表中，选择在其中创建运行的区域。
3. 点击制品的**显示名称**可查看其沿袭图表。

   系统会显示一个静态图标，其中显示属于此沿袭图表的工件和作业。
4. 点击相应的制品或执行作业可了解详情。

## 使用 Knowledge Catalog 分析流水线制品的沿袭

Knowledge Catalog 会发现Google Cloud 资源中的元数据，包括 Agent Platform Pipelines 制品（如模型、托管式数据集），以及在 Knowledge Catalog 中可发现的其他Google Cloud 资源。您可以使用 Knowledge Catalog 的元数据搜索功能发现这些制品并查看其沿袭图。

如需详细了解 Knowledge Catalog 元数据搜索功能，请参阅[在 Knowledge Catalog 中搜索资源](https://docs.cloud.google.com/dataplex/docs/search-assets?hl=zh-cn)。

请注意，Knowledge Catalog 可能无法在支持 Agent Platform Pipelines 的所有区域使用。如果您的区域不支持 Knowledge Catalog，请改用 Vertex ML Metadata。[查看 Knowledge Catalog 支持的区域列表。](https://docs.cloud.google.com/dataplex/docs/locations?hl=zh-cn)

请按照以下说明在 Knowledge Catalog 上查看流水线制品的沿袭图表：

1. 如需在 Google Cloud 控制台中启动 Knowledge Catalog 搜索查询，请前往 Knowledge Catalog **搜索**页面。

   [转到搜索](https://console.cloud.google.com/dataplex/dp-search?hl=zh-cn)
2. 使用过滤条件搜索制品。例如，您可以使用**数据类型**过滤条件来指定制品类型，例如模型、数据集或 BigQuery 表。如需了解详情，请参阅[在 Knowledge Catalog 中搜索资源](https://docs.cloud.google.com/dataplex/docs/search-assets?hl=zh-cn)。

   您也可以[在搜索字段中定义查询](https://docs.cloud.google.com/dataplex/docs/search-syntax?hl=zh-cn)。
3. 如需查看制品的沿袭，请点击制品的名称，然后点击**沿袭**标签页。

   在沿袭图中，Agent Platform 进程前面带有

   ![Agent Platform 沿袭图标](https://docs.cloud.google.com/static/dataplex/images/vertex-lineage-icon.png?hl=zh-cn)

   。
   其中包括流水线制品、流水线组件和流水线模板。

  - 如需查看进程的详细信息，请点击沿袭图中的相应进程。

    > **注意**： 只有在使用完全限定名称 (FQN) 在 Knowledge Catalog 中对进程进行了编目时，进程详细信息才可用。
  - 对于基于流水线运行中的流水线任务的进程，您可以执行以下操作：

    - 点击**“详细信息”标签页**中的**在 Agent Platform 中打开**，即可在 Agent Platform 中查看流水线运行。如需查看流水线运行的运行时详细信息（例如状态、时间戳和属性），请点击**更多**。如需在 Agent Platform 中查看流水线运行，请点击**在 Agent Platform 中打开**。

  - 对于基于流水线模板的流程，您可以执行以下操作：

    - 如需在 Agent Platform 中查看模板详情，请在**“详细信息”标签页**中点击**在 Agent Platform 中打开**。
    - 在**运行**标签页中查看流水线运行中创建的流水线任务列表。如需在 Agent Platform 中查看流水线模板的详细信息，请点击**更多**，然后点击**在 Agent Platform 中打开**。

## 后续步骤

- 了解如何[运行流水线](run-pipeline.md)。
- 开始[直观呈现和分析流水线结果](visualize-pipeline.md)。
- 了解如何[构建机器学习流水线](build-pipeline.md)。
