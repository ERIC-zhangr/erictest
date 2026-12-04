---
title: "使用 Cloud Profiler 分析模型训练性能：笔记本"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-tensorboard-profiler-training-performance?hl=zh-cn
---

在本教程中，您将了解如何为自定义训练作业启用 Profiler。

## 笔记本：使用 Cloud Profiler 分析模型训练性能

> 如需查看使用 分析模型训练性能的示例，请在以下某个环境中运行“使用 Cloud Profiler 分析模型训练性能”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_profiler_custom_training.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_profiler_custom_training.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_profiler_custom_training.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_profiler_custom_training.ipynb)

本教程使用以下 Google Cloud 机器学习服务和资源：

- Gemini Enterprise Agent Platform 训练
- Vertex AI TensorBoard

执行的步骤包括：

- 设置服务账号和 Cloud Storage 存储桶。
- 创建 Vertex AI TensorBoard 实例。
- 创建并运行启用了 Profiler 的自定义训练作业。
- 查看 Profiler 信息中心以调试模型训练性能。

## 相关内容

- [使用 Profiler 分析模型训练性能](../../training/tensorboard-profiler.md)
