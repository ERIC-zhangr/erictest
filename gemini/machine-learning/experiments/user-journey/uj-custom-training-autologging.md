---
title: "自定义训练自动日志记录：笔记本"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-custom-training-autologging?hl=zh-cn
---

作为数据科学家，在试验大型模型时，您需要一种方法在可扩缩的训练服务上运行实验，以记录参数和指标。这样可实现可再现性。

借助 Gemini Enterprise Agent Platform 训练和实验自动日志记录集成，您可以大规模运行机器学习实验，并使用 `enable_autolog` 参数自动记录其参数和指标。

## 笔记本：Vertex AI Experiments：自定义训练自动日志记录 - 本地脚本

> 如需查看通过本地脚本开始使用自定义自动日志记录功能的示例，请在以下任一环境中运行“ Experiments：自动日志记录”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/get_started_with_custom_training_autologging_local_script.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fexperiments%2Fget_started_with_custom_training_autologging_local_script.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fexperiments%2Fget_started_with_custom_training_autologging_local_script.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/get_started_with_custom_training_autologging_local_script.ipynb)

本教程使用以下 Google Cloud 机器学习服务和资源：

- Vertex AI Experiments
- Gemini Enterprise Agent Platform 训练

执行的步骤包括：

1. 在脚本中规范化模型实验。
2. 使用本地脚本在 Gemini Enterprise Agent Platform 训练上运行模型训练。
3. 在 Vertex AI Experiments 中查看机器学习实验参数和指标。

## 相关内容

- [使用实验跟踪运行训练作业](../run-training-job-experiments.md)
