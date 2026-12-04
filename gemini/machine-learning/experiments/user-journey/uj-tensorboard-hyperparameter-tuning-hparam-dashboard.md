---
title: "使用 HParams 信息中心进行 Vertex AI TensorBoard 超参数调优：笔记本"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-tensorboard-hyperparameter-tuning-hparam-dashboard?hl=zh-cn
---

在此笔记本中，您将使用 TensorFlow 训练模型并执行超参数调优。您还可以在 Vertex AI TensorBoard 中记录超参数和指标。

## 笔记本：使用 HParams 信息中心进行 Vertex AI TensorBoard 超参数调优

> 如需查看使用 TensorFlow 进行超参数调优的示例，请在以下某个环境中运行“使用 HParams 信息中心进行 Vertex AI TensorBoard 超参数调优”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_hyperparameter_tuning_with_hparams.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_hyperparameter_tuning_with_hparams.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_hyperparameter_tuning_with_hparams.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_hyperparameter_tuning_with_hparams.ipynb)

本教程使用以下 Gemini Enterprise Agent Platform 服务和资源：

- Vertex AI TensorBoard
- Gemini Enterprise Agent Platform 实验

执行的步骤包括：

- 调整各 TensorFlow 运行，以记录它们的超参数和指标。
- 开始执行各运行并将它们全部记录在一个父级目录下。
- 在 TensorBoard 的 HParams 信息中心内直观呈现结果。

## 相关内容

- [Vertex AI TensorBoard](../tensorboard-introduction.md)
