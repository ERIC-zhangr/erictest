---
title: "将 Vertex AI TensorBoard 与 Gemini Enterprise Agent Platform Pipelines 集成使用：笔记本"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-tensorboard-integration-pipelines?hl=zh-cn
---

在本教程中，您将了解如何使用 KFP SDK 创建训练流水线，在 Gemini Enterprise Agent Platform Pipelines
中执行该流水线，并在 Vertex AI TensorBoard 上近乎实时地监控训练过程。

> 如需查看 TensorBoard 与流水线集成的示例，
> 请在以下任一环境中运行“Vertex AI TensorBoard 与 Vertex AI Pipelines 集成”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_vertex_ai_pipelines_integration.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_vertex_ai_pipelines_integration.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_vertex_ai_pipelines_integration.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_vertex_ai_pipelines_integration.ipynb)

本教程使用以下 Google Cloud 机器学习服务和资源：

- Gemini Enterprise Agent Platform 训练
- Vertex AI TensorBoard
- Gemini Enterprise Agent Platform Pipelines

执行的步骤包括：

- 设置服务账号和 Cloud Storage 存储桶。
- 使用自定义训练代码构建 Kubeflow Pipelines (KPT)。
- 在 Gemini Enterprise Agent Platform Pipelines 中编译和执行启用了 Vertex AI TensorBoard 的 KFP 流水线，以实现近乎实时的监控。

## 相关内容

- [将 Vertex AI TensorBoard 与 Gemini Enterprise Agent Platform Pipelines 搭配使用](../tensorboard-with-pipelines.md)
