---
title: "Gemini Enterprise Agent Platform 实验使用入门：笔记本"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-get-started-vertex-ai-experiments?hl=zh-cn
---

本教程演示了如何在生产环境中使用 Gemini Enterprise Agent Platform，并介绍了 Vertex AI Experiments 的入门。

## 笔记本：Vertex AI Experiments 使用入门

> 如需查看 Vertex AI Experiments 使用入门示例，请在以下任一环境中运行“ Experiments 使用入门”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/get_started_with_vertex_experiments.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fexperiments%2Fget_started_with_vertex_experiments.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fexperiments%2Fget_started_with_vertex_experiments.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/get_started_with_vertex_experiments.ipynb)

本教程使用以下 Google Cloud 机器学习服务：

- Vertex AI Experiments
- Vertex ML Metadata
- Gemini Enterprise Agent Platform 训练

执行的步骤包括：

- 本地（笔记本）训练

  - 创建实验。
  - 在实验中创建第一次运行。
  - 记录参数和指标。
  - 创建制品沿袭。
  - 直观呈现实验结果。
  - 执行第二次运行。
  - 比较实验中的两次运行。

- Cloud（智能体平台）训练

  - 在训练脚本中：

    - 创建实验。
    - 记录参数和指标。
    - 创建制品沿袭。

  - 创建 Gemini Enterprise Agent Platform 训练自定义作业。
  - 执行自定义作业。
  - 直观呈现实验结果。

## 相关内容

- [Vertex AI Experiments 简介](../intro-vertex-ai-experiments.md)
