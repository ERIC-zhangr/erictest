---
title: "面向 BigQuery 用户的 Gemini Enterprise Agent Platform"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/beginner/bqml?hl=zh-cn
---

本页面介绍 Gemini Enterprise Agent Platform 与 [BigQuery](https://docs.cloud.google.com/bigquery/docs/introduction?hl=zh-cn) 之间的差异，并说明如何将 Gemini Enterprise Agent Platform 与现有的 BigQuery 工作流集成。Gemini Enterprise Agent Platform 和 BigQuery 协同工作，以满足机器学习和 MLOps 使用场景的需要。

如需详细了解 Gemini Enterprise Agent Platform 和 BigQuery 之间的模型训练差异，请参阅[选择训练方法](../start/training-methods.md)。

## Gemini Enterprise Agent Platform 与 BigQuery 之间的差异

本部分介绍 Gemini Enterprise Agent Platform、BigQuery 和 BigQuery ML 服务。

### Gemini Enterprise Agent Platform：端到端 AI/机器学习平台

Agent Platform 是一个用于模型开发和治理的 AI/机器学习平台。常见用例包括下列各项：

- 机器学习任务，例如时序预测、常规预测、推荐和异常值检测
- 生成式 AI 任务，例如：

  - 文本生成、分类、摘要和提取
  - 代码生成和补全
  - 图片生成
  - 嵌入生成

您可以使用 BigQuery 为 Agent Platform 模型准备训练数据，然后[将这些数据作为特征在 Agent Platform Feature Store 中提供](../featurestore/latest/sync-data.md)。

您可以通过以下三种方式在 Agent Platform 中训练模型：

- [AutoML](beginners-guide.md)：无需编写代码即可基于图片、表格和视频数据集训练模型。
- [自定义训练](../training/understanding-training-service.md)：运行为您的特定应用场景量身定制的训练代码。
- [Ray on Agent Platform](../open-source/ray.md)：使用 Ray 扩展 AI 和 Python 应用（例如机器学习）。

您还可以导入在其他平台（例如 BigQuery ML 或 XGBoost）上训练的模型。

您可以将自定义训练的模型注册到 [Model Registry](../model-registry/introduction.md)。您还可以导入在 Gemini Enterprise Agent Platform 外部训练的模型，并将其注册到 Model Registry。您无需注册 AutoML 模型；它们会在创建时自动注册。

在注册表中，您可以管理模型版本、部署到端点以进行在线预测、执行模型评估、使用 Gemini Enterprise Agent Platform Model Monitoring 对部署进行监控以及利用 [Vertex Explainable AI](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview?hl=zh-cn)。

**可用的语言：**

- [Agent Platform SDK](../python-sdk/use-sdk.md) 支持 Python、Java、Node.js 和 Go。

### BigQuery：无服务器、多云企业数据仓库

[BigQuery](https://docs.cloud.google.com/bigquery/docs/introduction?hl=zh-cn) 是一种全代管式企业数据仓库，可帮助您使用机器学习、地理空间分析和商业智能等内置功能管理和分析数据。BigQuery 表可通过 SQL 查询，并且主要使用 SQL 的数据科学家只需使用几行代码即可运行大型查询。

您还可以将 BigQuery 用作在 Agent Platform 中构建表格和自定义模型时引用的数据存储区。如需详细了解如何将 BigQuery 用作数据存储区，请参阅 [BigQuery 存储概览](https://docs.cloud.google.com/bigquery/docs/storage_overview?hl=zh-cn)。

**可用的语言：**

- 适用于 BigQuery 的 SDK。如需了解详情，请参阅 [BigQuery API 客户端库](https://docs.cloud.google.com/bigquery/docs/reference/libraries?hl=zh-cn)。
- GoogleSQL
- 旧版 SQL

如需了解详情，请参阅 [BigQuery SQL 方言](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/introduction?hl=zh-cn#bigquery-sql-dialects)。

### BigQuery ML：直接在 BigQuery 中进行机器学习

借助 BigQuery ML，您可以在 BigQuery 中开发和调用模型。借助 BigQuery ML，您可以使用 SQL 直接在 BigQuery 中训练机器学习模型，而无需移动数据或担心底层训练基础架构。您可以为 BigQuery ML 模型创建批量预测，以从 BigQuery 数据中获取数据洞见。

您还可以使用 BigQuery ML 访问 Agent Platform 模型。您可以基于 [Agent Platform 内置模型](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model?hl=zh-cn)（如 Gemini）或 [Agent Platform 自定义模型](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-https?hl=zh-cn)创建 BigQuery ML 远程模型。您可以在 BigQuery 中使用 SQL 与远程模型互动，就像使用任何其他 BigQuery ML 模型一样，但远程模型的所有训练和推理都在 Agent Platform 中处理。

**可用的语言：**

- GoogleSQL
- [BigQuery 客户端库](https://docs.cloud.google.com/bigquery/docs/reference/libraries?hl=zh-cn)

如需详细了解使用 BigQuery ML 的优势，请参阅 [BigQuery 中的 AI 和机器学习简介](https://docs.cloud.google.com/bigquery/docs/bqml-introduction?hl=zh-cn)。

## 在 Agent Platform 中管理 BigQuery ML 模型的优势

您可以将 BigQuery ML 模型注册到 Model Registry，以便在 Agent Platform 中管理这些模型。在 Agent Platform 中管理 BigQuery ML 模型有两个主要优势：

- **在线模型部署**：BigQuery ML 仅支持对模型进行批量预测。如需进行在线预测，您可以在 BigQuery ML 中训练模型，并通过 Model Registry 将模型部署到 Agent Platform 端点。
- **MLOps 功能**：如果模型通过持续训练保持最新状态，则模型表现最出色。Agent Platform 提供的 MLOps 工具会自动监控和重新训练模型，以持续保证预测的准确性。借助 Agent Platform 流水线，您可以使用 BigQuery 运算符将任何 BigQuery 作业（包括 BigQuery ML）插入到机器学习流水线中。借助 Gemini Enterprise Agent Platform Model Monitoring，您可以随着时间的推移监控 BigQuery ML 预测。

![Google Cloud 产品及其在 MLOps 工作流中的位置](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/mlops_bq2_new.png?hl=zh-cn)

如需了解如何将 BigQuery ML 模型注册到 Model Registry，请参阅[使用 Agent Platform 管理 BigQuery ML 模型](https://docs.cloud.google.com/bigquery/docs/managing-models-vertex?hl=zh-cn)。

## 相关笔记本教程

| 您想要执行什么操作？ | 资源 |
| --- | --- |
| 使用 BigQuery ML 和 Agent Platform 上的基础模型在 BigQuery 表或非结构化数据上生成文本 | [使用 BigQuery ML 和 Agent Platform 中的基础模型生成文本](https://docs.cloud.google.com/bigquery/docs/generate-text-tutorial?hl=zh-cn) |
| 使用 BigQuery ML 基于文本和图片生成向量嵌入 | [从 BigQuery ML 调用 Agent Platform 中的多模态嵌入端点，以生成用于语义搜索的嵌入](https://github.com/GoogleCloudPlatform/bigquery-ml-utils/blob/master/notebooks/bqml-generate-embedding-with-multimodalembedding-model.ipynb) |
| 使用两个 Agent Platform Tabular Workflows 流水线，以使用不同的配置训练 AutoML 模型。 | [表格工作流：AutoML 表格流水线](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/automl_tabular_on_vertex_pipelines.ipynb) |
| 使用 Python 版 Agent Platform SDK 训练用于表格回归的 AutoML 模型，并从该模型获得批量预测。 | [Python 版 Agent Platform SDK：使用 BigQuery 进行批量预测的表格回归模型的 AutoML 训练](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/sdk_automl_tabular_regression_batch_bq.ipynb) |
| 在 BigQuery ML 中训练和评估意愿模型，以预测移动游戏的用户留存率。 | [使用 Google Analytics 4 和 BigQuery ML 为游戏开发者提供流失预测结果](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/workbench/gaming_churn_prediction/churn_prediction_for_game_developers.ipynb) |
| 使用 BigQuery ML 基于 CDM 价格数据执行价格优化。 | [基于 CDM 价格数据分析价格优化](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/workbench/pricing_optimization/pricing-optimization.ipynb) |

## 后续步骤

- 如需开始使用 Gemini Enterprise Agent Platform，请参阅：

  - [选择训练方法](../start/training-methods.md)
  - [将 BigQuery ML 模型与 Model Registry 集成](../model-registry/model-registry-bqml.md)
