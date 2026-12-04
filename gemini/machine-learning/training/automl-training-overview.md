---
title: "AutoML 训练概览"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-training-overview?hl=zh-cn
---

Gemini Enterprise Agent Platform 上的 AutoML（自动化机器学习）提供了一种只需极少的工作量和机器学习专业知识即可训练出高质量机器学习模型的方法。本页面简要介绍了用于在 Gemini Enterprise Agent Platform 上训练和使用您自己的模型的工作流。

## 您可以使用 AutoML 构建的模型类型

您可以构建的模型类型取决于您拥有的数据类型。Gemini Enterprise Agent Platform 会为以下数据类型和模型目标提供 AutoML 解决方案：

| 数据类型 | 支持的目标 |
| --- | --- |
| 图片数据 | 分类、对象检测 |
| 表格数据 | 分类/回归、预测。 |

> **注意**：如果您有机器学习设置方面的问题且需要 Google 数据科学家的帮助，请与您的 Google 客户经理联系。

无论数据类型或目标如何，用于训练和使用 AutoML 模型的工作流都是相同的：

1. 准备训练数据。
2. 创建数据集。
3. 训练模型。
4. 评估和迭代模型。
5. 从模型获取推理结果。
6. 解读推理结果。

## 图片数据

AutoML 使用机器学习来分析图片数据的内容。您可以使用 AutoML 训练机器学习模型，以对图片进行分类或查找图片数据中的对象。

利用 Gemini Enterprise Agent Platform，您可以通过基于图片的模型进行在线推理和批量推理。在线推理是指向模型端点发出同步请求。如果您要发出请求以响应应用输入，或者在其他需要及时推理的情况下，可以使用在线推理。批量推理是异步请求。您可以直接从模型资源请求批量推理，而无需将模型部署到端点。对于图片数据，如果您不需要获得即时响应并且希望通过一个请求处理累积数据，则可以使用批量推理。

### 对图片进行分类

**分类**模型会分析图片数据，并返回适用于图片的内容类别列表。例如，您可以训练一个模型，将图片分类为包含猫或不包含猫，也可以训练一个模型，将狗图片按品种分类。

文档：[准备数据](../image-data/classification/prepare-data.md) | [创建数据集](../image-data/classification/create-dataset.md) | [训练模型](../image-data/classification/train-model.md) | [评估模型](../image-data/classification/evaluate-model.md) | [获取推理结果](../image-data/classification/get-predictions.md) | [解读结果](../image-data/classification/interpret-results.md)

> 如需查看如何在更全面的工作流中训练图片分类模型并获取批量预测的示例，请在以下任一环境中运行“适用于批量预测的 AutoML 训练图片分类模型”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/automl_image_classification_batch_prediction.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fautoml%2Fautoml_image_classification_batch_prediction.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fautoml%2Fautoml_image_classification_batch_prediction.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/automl_image_classification_batch_prediction.ipynb)

### 对图片进行对象检测

**对象检测**模型会分析图片数据，并为在图片中找到的所有对象返回注解，其中包含每个对象的标签和边界框位置。例如，您可以训练一个模型，找到图片数据中猫的位置。

文档：[准备数据](../image-data/object-detection/prepare-data.md) | [创建数据集](../image-data/object-detection/create-dataset.md) | [训练模型](../image-data/object-detection/train-model.md) | [评估模型](../image-data/object-detection/evaluate-model.md) | [获取推理结果](../image-data/object-detection/get-predictions.md) | [解读结果](../image-data/object-detection/interpret-results.md)

> 如需查看如何在更完整的工作流中训练对象检测模型并获取在线推理结果的示例，请在以下任一环境中运行“适用于在线预测的 AutoML 训练图片对象检测模型”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/automl_image_object_detection_online_prediction.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fautoml%2Fautoml_image_object_detection_online_prediction.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fautoml%2Fautoml_image_object_detection_online_prediction.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/automl_image_object_detection_online_prediction.ipynb)

> 如需查看如何在更全面的工作流中训练对象检测模型并获取批量推理结果的示例，请在以下任一环境中运行“适用于批量预测的 AutoML 训练图片对象检测模型”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/sdk_automl_image_object_detection_batch.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fautoml%2Fsdk_automl_image_object_detection_batch.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fautoml%2Fsdk_automl_image_object_detection_batch.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/sdk_automl_image_object_detection_batch.ipynb)

## 表格数据

利用 Agent Platform，您可以通过简单的流程和界面使用表格数据执行机器学习。您可以为表格数据问题创建以下模型类型：

- **二元分类**模型可预测二元结果（二者选一）。此模型类型用于是非问题。例如，您可能想要构建一个二元分类模型来预测客户是否会购买订阅。一般而言，二元分类问题所需的数据比其他模型类型少。
- **多类别分类**模型可从三个或更多个互不关联的类别中预测一个类别。使用此模型类型进行分类。例如，作为零售商，您可能希望构建一个多类别分类模型来将客户划分为不同的角色。
- **回归**模型可预测连续值。例如，作为零售商，您可能希望构建一个回归模型来预测客户下个月的支出。
- **预测**模型可预测一系列值。例如，作为零售商，您可能希望预测未来 3 个月的产品每日需求，以便提前备妥适当数量的商品库存。

如需了解详情，请参阅[表格数据概览](../tabular-data/overview.md)。

如果您的表格数据存储在 BigQuery ML 中，则可以直接在 BigQuery ML 中训练 AutoML 表格模型。如需了解详情，请参阅 [AutoML 表格参考文档](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-automl?hl=zh-cn)。

## 后续步骤

- [AutoML 新手指南](../beginner/beginners-guide.md)
