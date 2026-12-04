---
title: "使用预构建容器进行 Vertex AI TensorBoard 自定义训练：笔记本"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-tensorboard-custom-training-prebuilt-container?hl=zh-cn
---

在本教程中，您将了解如何使用预构建容器创建自定义训练作业，并在 Vertex AI TensorBoard 上近乎实时地监控训练过程。

> 如需查看使用预构建容器进行 TensorBoard 自定义训练的示例，请在以下某个环境中运行“使用预构建容器进行 Vertex AI TensorBoard 自定义训练”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_custom_training_with_prebuilt_container.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_custom_training_with_prebuilt_container.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_custom_training_with_prebuilt_container.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_custom_training_with_prebuilt_container.ipynb)

本教程使用以下 Google Cloud 机器学习服务和资源：

- Gemini Enterprise Agent Platform 训练
- Vertex AI TensorBoard

执行的步骤包括：

- 设置服务账号和 Cloud Storage 存储桶。
- 编写自定义训练代码。
- 封装训练代码并将其上传到 Cloud Storage。
- 创建并启动启用了 Vertex AI TensorBoard 的自定义训练作业，以实现近乎实时的监控。

## 相关内容

- [Vertex AI TensorBoard](../tensorboard-introduction.md)
- [自定义训练](../../training/overview.md)
