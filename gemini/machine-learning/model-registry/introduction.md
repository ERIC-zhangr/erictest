---
title: "Model Registry 简介"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/introduction?hl=zh-cn
---

> 如需查看 Model Registry 使用入门示例，
> 请在以下任一
> 环境中运行“使用入门 ”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_registry/get_started_with_model_registry.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fmodel_registry%2Fget_started_with_model_registry.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fmodel_registry%2Fget_started_with_model_registry.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_registry/get_started_with_model_registry.ipynb)

Gemini Enterprise Agent Platform 上的 Model Registry 是一个中央代码库，您可以在其中管理机器学习模型的生命周期。

借助 Model Registry，您可以大致了解模型，以便更好地组织、跟踪和训练新版本。

如果您想要部署模型版本，可以直接从注册数据库将其分配给端点，也可以使用别名将模型部署到端点。

Model Registry 支持自定义模型和所有 AutoML 数据类型 - 表格和图片。

Model Registry 还可支持 BigQuery ML 模型。如果您有在 BigQuery ML 中训练的模型，则无需从 BigQuery ML 导出这些模型或将其导入 Model Registry，即可将它们注册到 Model Registry。

在模型版本详情页面中，您可以进行评估、部署到端点、设置批量推理以及查看特定模型的详细信息。

Model Registry 提供了一个简单易用的界面，方便您管理效果最佳的模型并将其部署到生产环境。

有许多有效的工作流用于 Model Registry。

请遵循以下准则，以了解您可以在 Model Registry 中执行的操作以及在模型训练过程中的各个阶段可以执行的操作。

- 将模型导入 Model Registry。
- 创建新模型，为模型版本分配默认别名，准备好投入到生产环境。
- 添加其他别名或标签，以帮助您管理和整理模型和模型版本。
- 将模型部署到端点以进行在线推理。
- 运行批量推理并启动模型评估流水线。
- 在模型详情页面查看模型详细信息并查看性能指标。

  如需详细了解如何将 BigQuery ML 模型与 Gemini Enterprise Agent Platform 集成，请参阅
  [BigQuery ML 文档。](https://docs.cloud.google.com/bigquery/docs/managing-models-vertex?hl=zh-cn)

## 使用 Knowledge Catalog 搜索和发现模型

Knowledge Catalog 是一个用于存储、管理和访问元数据的平台。借助 Knowledge Catalog，您可以跨项目和区域搜索 Agent Platform 模型。

如需了解详情，请参阅 [Knowledge Catalog 中的数据目录管理简介](https://docs.cloud.google.com/dataplex/docs/catalog-overview?hl=zh-cn)。

## 后续步骤

如需开始使用 Model Registry，请参阅以下内容：

- [将模型导入 Agent Platform](import-model.md)
- [使用 Model Registry 进行模型版本控制](versioning.md)
- [如何使用模型版本别名](model-alias.md)
- [在 Model Registry 中复制模型](copy-model.md)
