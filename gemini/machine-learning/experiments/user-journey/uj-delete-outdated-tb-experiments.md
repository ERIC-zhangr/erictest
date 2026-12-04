---
title: "删除过时的 Vertex AI TensorBoard 实验：笔记本"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-delete-outdated-tb-experiments?hl=zh-cn
---

在本教程中，您将学习如何删除过时的 Vertex AI TensorBoard 实验以避免不必要的存储费用。

## 笔记本

> 如需查看关于在 TensorBoard 中删除过时实验的示例，请在以下任一环境中运行“删除 TensorBoard 中过时的实验”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/delete_outdated_tensorboard_experiments.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fexperiments%2Fdelete_outdated_tensorboard_experiments.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fexperiments%2Fdelete_outdated_tensorboard_experiments.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/delete_outdated_tensorboard_experiments.ipynb)

本教程使用以下 Google Cloud 机器学习服务：

- Vertex AI TensorBoard

执行的步骤包括：

- 如何删除具有预定义键值标签对 `<label_key, label_value>` 的 Vertex AI TensorBoard 实验。
- 如何删除在 `create_time` 之前创建的 Vertex AI TensorBoard 实验。
- 如何删除在 `update_time` 之前创建的 Vertex AI TensorBoard 实验。

## 相关内容

- [创建或删除实验](../create-experiment.md)
