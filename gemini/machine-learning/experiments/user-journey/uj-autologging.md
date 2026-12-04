---
title: "自动日志记录：笔记本"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-autologging?hl=zh-cn
---

作为数据科学团队的一员，您希望在实验阶段尝试不同的建模方法。为保证可再现性，每种方法都有您需要手动跟踪的不同参数。Agent Platform SDK for Python 自动日志记录是一种使用 MLflow 的单行代码 SDK 功能，它提供与 Gemini Enterprise Agent Platform 上的实验及实验运行作业关联的自动指标和参数跟踪。

## 笔记本：Gemini Enterprise Agent Platform 上的实验自动日志记录

> 如需查看在 Gemini Enterprise Agent Platform 上的实验中使用自动日志记录的示例，请在以下任一环境中运行“ 实验：自动日志记录”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/get_started_with_vertex_experiments_autologging.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fexperiments%2Fget_started_with_vertex_experiments_autologging.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fexperiments%2Fget_started_with_vertex_experiments_autologging.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/get_started_with_vertex_experiments_autologging.ipynb)

在“Gemini Enterprise Agent Platform 上的实验：自动日志记录”笔记本中，您将学习如何使用 Gemini Enterprise Agent Platform 上的实验执行以下操作：

- 在 Agent Platform SDK for Python 中启用自动日志记录功能。
- 训练 scikit-learn 模型，并查看在不设置实验运行的情况下，产生的实验运行的指标和参数是否自动记录到 Gemini Enterprise Agent Platform 上的 Experiments。
- 训练 TensorFlow 模型，并通过使用 `aiplatform.start_run()` 和 `aiplatform.end_run()` 手动设置实验运行，检查自动记录到 Gemini Enterprise Agent Platform 上的 Experiments 的指标和参数。
- 在 Agent Platform SDK for Python 中停用自动日志记录功能，训练一个 PyTorch 模型并检查是否没有记录任何参数或指标。

## 相关内容

- [自动记录数据](../autolog-data.md#auto-created)
