---
title: "跟踪自定义训练作业的参数和指标：笔记本"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-track-params-metrics-custom-training?hl=zh-cn
---

此笔记本演示了如何使用 Agent Platform SDK for Python 跟踪 Gemini Enterprise Agent Platform 自定义训练作业的指标和参数，以及如何使用这些数据执行详细分析。

## 笔记本：

> 如需查看自定义训练作业的跟踪参数和指标的示例，请在以下任一环境中运行“跟踪自定义训练作业的参数和指标”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/ml_metadata/sdk-metric-parameter-tracking-for-custom-jobs.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fml_metadata%2Fsdk-metric-parameter-tracking-for-custom-jobs.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fml_metadata%2Fsdk-metric-parameter-tracking-for-custom-jobs.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/ml_metadata/sdk-metric-parameter-tracking-for-custom-jobs.ipynb)

本教程使用以下 Google Cloud 机器学习服务和资源：

- Gemini Enterprise Agent Platform 数据集
- Gemini Enterprise Agent Platform 模型
- Gemini Enterprise Agent Platform 端点
- Gemini Enterprise Agent Platform 自定义训练作业
- Vertex AI Experiments

执行的步骤包括：

1. 跟踪自定义训练作业的训练参数和预测指标。
2. 提取并分析 Vertex AI Experiments 中的所有参数和指标。

## 相关内容

- [Vertex ML Metadata](../../ml-metadata/introduction.md)
- [自定义训练概览](../../training/overview.md)
- [端点](../../python-sdk/prediction-classes.md#endpoint)
- [创建和管理实验运行](../create-manage-exp-run.md#vertex-ai-sdk-for-python)
