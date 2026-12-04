---
title: "使用 Agent Platform 评估模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/using-model-evaluation?hl=zh-cn
---

本页面介绍了如何使用 Gemini Enterprise Agent Platform 评估模型。如需大致了解该工作流，请参阅 [Agent Platform 中的模型评估](introduction.md)。

## 前提条件

1. 按照[设置项目和开发环境](../start/cloud-environment.md)中的步骤执行操作。此外，请启用以下服务：

  - [Compute Engine API](https://console.cloud.google.com/apis/enableflow?apiid=compute.googleapis.com&hl=zh-cn)
  - [Dataflow API](https://console.cloud.google.com/apis/enableflow?apiid=dataflow.googleapis.com&hl=zh-cn)

2. Agent Platform 可以评估通过 AutoML 或自定义训练进行训练的模型。根据 Google Cloud 控制台指南，您应该将经过训练的模型[导入 Gemini Enterprise Agent Platform Model Registry](../model-registry/import-model.md)。
3. 将测试数据集上传到 [BigQuery](https://docs.cloud.google.com/bigquery/docs/loading-data?hl=zh-cn) 或 [Cloud Storage](https://docs.cloud.google.com/storage/docs/uploading-objects?hl=zh-cn)。测试数据集应包含标准答案，即预计的推理实际结果。获取指向文件或数据集 ID 的链接。
4. 以 BigQuery 表或 Cloud Storage URI 的形式提供[批量推理输出](../predictions/get-batch-predictions.md)。
5. 确保您的[默认 Compute Engine 服务账号](https://docs.cloud.google.com/iam/docs/service-account-types?hl=zh-cn#default)具有以下 [IAM 权限](../general/iam-permissions.md)：

  - Agent Platform Administrator (`roles/aiplatform.admin`)
  - Vertex AI Service Agent
    (`roles/aiplatform.serviceAgent`)
  - Storage Object Admin (`roles/storage.objectAdmin`)
  - Dataflow Worker (`roles/dataflow.worker`)
  - BigQuery Data Editor (`roles/bigquery.dataEditor`)（仅当您以 BigQuery 表的形式提供数据时才需要）

## 创建评估

### 控制台

1. 在 Google Cloud 控制台中，前往“Gemini Enterprise Agent Platform 模型”页面。

   [转到“模型”页面](https://console.cloud.google.com/agent-platform/models?hl=zh-cn)
2. 点击要评估的模型的名称。
3. 点击模型的版本号。
4. 在**评估**标签页上，点击**创建评估**。
5. 输入**评估名称**。
6. 选择一个**目标**，例如分类或回归。
7. 输入**评估目标列名称**，这是训练数据中要针对其训练模型进行预测的列。
8. 在**选择来源**部分，选择测试数据集的来源。

  1. 在 **BigQuery 表**部分，输入 **BigQuery 路径**。
  2. 在 **Cloud Storage 上的文件**部分，输入 **Cloud Storage 路径**。

9. 在**批量预测输出**部分，选择一种输出格式。

  1. 输入 BigQuery 路径或 Cloud Storage URI。

10. 点击**开始评估**。

### Python

如需在 Gemini Enterprise Agent Platform Pipelines 中查看 Agent Platform API 模型评估工作流，请参阅以下模型类型的示例笔记本：

- [AutoML 表格分类](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/automl_tabular_classification_model_evaluation.ipynb?hl=zh-cn)
- [AutoML 表格回归](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/automl_tabular_regression_model_evaluation.ipynb?hl=zh-cn)
- [自定义表格分类](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/custom_tabular_classification_model_evaluation.ipynb?hl=zh-cn)
- [自定义表格回归](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/custom_tabular_regression_model_evaluation.ipynb?hl=zh-cn)

### Python SDK

使用 Agent Platform 评估模型的 SDK 尚处于实验阶段。如需申请访问权限，请联系您的 Google Cloud 客户经理。

Agent Platform 会在模型评估作业完成后自动发送邮件通知。

## 查看评估指标

> **注意**：对于注册到 Model Registry 的 [BigQuery ML 模型](https://docs.cloud.google.com/bigquery/docs/model_eval?hl=zh-cn)，Gemini Enterprise Agent Platform 仅显示回归和二元分类模型的评估指标。

### 控制台

1. 在 Google Cloud 控制台中，前往“Gemini Enterprise Agent Platform 模型”页面。

   [转到“模型”页面](https://console.cloud.google.com/agent-platform/models?hl=zh-cn)
2. 导航到模型版本。
3. 在**评估**标签页中查看指标。

### Python

如需在 Gemini Enterprise Agent Platform Pipelines 中查看 Agent Platform API 模型评估工作流，请参阅以下模型类型的示例笔记本：

- [AutoML 表格分类](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/automl_tabular_classification_model_evaluation.ipynb?hl=zh-cn)
- [AutoML 表格回归](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/automl_tabular_regression_model_evaluation.ipynb?hl=zh-cn)
- [自定义表格分类](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/custom_tabular_classification_model_evaluation.ipynb?hl=zh-cn)
- [自定义表格回归](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/custom_tabular_regression_model_evaluation.ipynb?hl=zh-cn)

### Python SDK

使用 Agent Platform 评估模型的 SDK 尚处于实验阶段。如需注册该实验性功能，请填写[新手入门表单](https://docs.google.com/forms/d/159DJxDx8cQpsjwsNkS7j-qCwsz2uTDVwVQPv4ZfWM50/viewform?edit_requested=true&hl=zh-cn)。

## 比较评估指标

您可以对不同模型、模型版本和评估作业的评估结果进行比较。如需详细了解模型版本控制，请参阅 [Model Registry 中的版本控制](../model-registry/versioning.md)。

您只能比较相同类型的模型，例如分类、回归或预测。在比较不同的模型时，所有模型版本的类型必须相同。

一次最多只能比较 5 个评估。

1. 在 Google Cloud 控制台中，前往 Gemini Enterprise Agent Platform Model Registry：

   [转到“模型”页面](https://console.cloud.google.com/agent-platform/models?hl=zh-cn)
2. 导航到您的模型或模型版本：

  - 如需在**模型**页面上比较不同的模型，请选中要比较的模型名称旁边的复选框。
  - 如需比较不同的模型版本，请执行以下操作：

    1. 点击**模型**页面上的模型名称以打开模型版本列表。
    2. 选中要比较的版本旁边的复选框。

  - 如需比较同一模型版本的多个评估作业，请执行以下操作：

    1. 点击**模型**页面上的模型名称以打开模型版本列表。
    2. 点击版本号。
    3. 选中要比较的评估作业旁边的复选框。

3. 点击**比较**。

## 后续步骤

- 了解如何[评估模型的公平性](intro-evaluation-fairness.md)。
