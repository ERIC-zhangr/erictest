---
title: "比较经过训练和评估的模型：笔记本"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-compare-models?hl=zh-cn
---

作为数据科学家，这是一个常见的工作流：在本地训练模型（在我的笔记本中）、记录参数、将训练时序指标记录到 Vertex AI TensorBoard，并记录评估指标。

您可以在 Google Cloud 控制台的“实验”页面上查看与实验关联的实验运行作业。

![训练参数和时序指标并记录到 TensorBoard](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/console-compare.png?hl=zh-cn)

## 笔记本：比较本地训练的模型

> 如需查看比较模型的示例，请在以下任一环境中运行“：跟踪本地训练的模型的参数和指标”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/comparing_local_trained_models.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fexperiments%2Fcomparing_local_trained_models.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fexperiments%2Fcomparing_local_trained_models.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/comparing_local_trained_models.ipynb)

在“Gemini Enterprise Agent Platform：跟踪本地训练的模型的参数和指标”笔记本中，您将学习如何使用 Vertex AI Experiments 执行以下操作：

- 记录模型参数。
- 将每个周期的损失和指标记录到 TensorBoard。
- 记录评估指标。
- 比较两个实验运行作业。

## 相关内容

- [将数据记录到实验运行作业中](../log-data.md)
