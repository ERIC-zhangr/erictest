---
title: "教程概览"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials?hl=zh-cn
---

此处提供的每个教程会逐步引导您完成特定的人工智能 (AI) 工作流，创建此工作流旨在表示最常见的任务并说明 Gemini Enterprise Agent Platform 的功能。选择与您的数据类型和 AI 任务最匹配的教程。完成相应教程后，您可以利用学到的模式来解决自己的 AI 问题。Gemini Enterprise Agent Platform 提供使用 Python SDK 的Google Cloud 控制台教程和笔记本教程。您可以直接在 Colab 中打开笔记本教程，将笔记本下载到您的首选环境，或[在 Vertex AI Workbench 中打开笔记本教程](../index.md#workbench)。

## 训练用于表格数据的分类模型

| ![表格分类训练简介](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/images/automl-tables.svg?hl=zh-cn) | 根据表格数据创建 Gemini Enterprise Agent Platform 数据集，然后使用 AutoML 训练分类模型。将此模型部署到端点并进行在线预测。 **Google Cloud 控制台**：您可以选择适用于 Google Cloud 控制台的包含分步说明的教程指南。 [在 cloud.google.com 上显示](tutorials/tabular-automl/overview.md) \| [在 Google Cloud 控制台](https://console.cloud.google.com/?walkthrough_id=vertex_tabular_part1&hl=zh-cn)中以交互式格式显示 **笔记本**：您可以选择将此教程作为笔记本运行。 [在 Colab 中运行](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/automl-tabular-classification.ipynb?hl=zh-cn) \| [在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https:%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fautoml%2Fautoml-tabular-classification.ipynb?hl=zh-cn) \| [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/automl-tabular-classification.ipynb) \| [在 Gemini Enterprise Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/notebooks/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2F&hl=zh-cn) |
| --- | --- |

## 训练用于表格数据的回归模型

| ![表格回归训练简介](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/images/automl-tables.svg?hl=zh-cn) | 根据表格数据创建 Gemini Enterprise Agent Platform 数据集，然后使用 AutoML 训练回归模型。将模型部署到端点并进行在线预测或进行批量预测。 **笔记本**：您可以选择使用笔记本运行此教程并进行**在线预测**。 [在 Colab 中运行](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/sdk_automl_tabular_regression_online_bq.ipynb?hl=zh-cn) \| [在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https:%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fautoml%2Fsdk_automl_tabular_regression_online_bq.ipynb?hl=zh-cn) \| [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/sdk_automl_tabular_regression_online_bq.ipynb) \| [在 Gemini Enterprise Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/notebooks/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2F&hl=zh-cn) **笔记本**：您可以选择使用笔记本运行此教程并进行**批量预测**。 [在 Colab 中运行](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/sdk_automl_tabular_regression_batch_bq.ipynb?hl=zh-cn) \| [在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https:%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fautoml%2Fsdk_automl_tabular_regression_batch_bq.ipynb?hl=zh-cn) \| [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/sdk_automl_tabular_regression_batch_bq.ipynb) \| [在 Gemini Enterprise Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/notebooks/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2F&hl=zh-cn) |
| --- | --- |

## 训练用于表格数据的时序预测模型

| ![表格预测训练简介](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/images/automl-tables.svg?hl=zh-cn) | 根据表格数据创建 Gemini Enterprise Agent Platform 数据集，然后使用 AutoML 训练预测模型。进行批量预测。 **笔记本**：您可以选择将此教程作为笔记本运行。 [在 Colab 中运行](https://colab.sandbox.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/sdk_automl_tabular_forecasting_batch.ipynb?hl=zh-cn) \| [在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https:%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fautoml%2Fsdk_automl_tabular_forecasting_batch.ipynb?hl=zh-cn) \| [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/sdk_automl_tabular_forecasting_batch.ipynb) \| [在 Gemini Enterprise Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/notebooks/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2F&hl=zh-cn) |
| --- | --- |

## 训练用于图片数据的分类模型

| ![图片分类训练简介](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/images/automl-vision.svg?hl=zh-cn) | 根据图片数据创建 Gemini Enterprise Agent Platform 数据集，然后使用 AutoML 训练分类模型。将此模型部署到端点并进行在线预测。 **Google Cloud 控制台**：您可以选择适用于 Google Cloud 控制台的包含分步说明的教程指南。 [在 cloud.google.com 上显示](tutorials/image-classification-automl/overview.md) |
| --- | --- |

## 如何在 Gemini Enterprise Agent Platform Workbench 中打开笔记本

如需在 Vertex AI Workbench 实例中打开笔记本教程，请执行以下操作：

1. 点击[笔记本列表](tutorials/jupyter-notebooks.md)中的 **Vertex AI Workbench** 链接。该链接会打开 Vertex AI Workbench 控制台。
2. 在**部署到笔记本**屏幕中，输入新 Vertex AI Workbench 实例的名称，然后点击**创建**。
3. 该实例启动后，系统会显示**准备好打开笔记本**对话框，点击**打开**。
4. 在 **Confirm deployment to notebook server**（确认部署到笔记本服务器）页面上，选择**确认**。
5. 在运行笔记本之前，请选择 **Kernel > Restart Kernel and Clear all Outputs**（内核 > 重启内核并清除所有输出）。

## 后续步骤

- 查看 [Gemini Enterprise Agent Platform notebook 教程](tutorials/jupyter-notebooks.md)的完整列表。
- 详细了解[模型训练](training-overview.md)。
