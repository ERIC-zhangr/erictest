---
title: "比较流水线运行：笔记本"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-compare-pipeline-runs?hl=zh-cn
---

作为数据科学家，我有一个接受多个参数的训练流水线，我想将这些流水线的运行进行比较。

您可以在 Google Cloud 控制台的“实验”页面上查看与实验关联的流水线运行作业。

![比较流水线](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/experiment-runs-list.png?hl=zh-cn)

## 笔记本：将流水线作业直接记录到实验中

> 如需查看在 Vertex AI Experiments 中比较流水线运行的示例，请在以下任一环境中运行“使用 Experiments 比较流水线运行”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/comparing_pipeline_runs.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fexperiments%2Fcomparing_pipeline_runs.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fexperiments%2Fcomparing_pipeline_runs.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/comparing_pipeline_runs.ipynb)

在“使用 Vertex AI Experiments 比较流水线运行”笔记本中，您将学习如何使用 Vertex AI Experiments 执行以下操作：

- 记录流水线作业。
- 比较不同的流水线作业。

涉及的步骤：

- 规范化训练组件。
- 构建训练流水线。
- 运行多个流水线作业并记录其结果。
- 比较不同的流水线作业。

## 相关内容

- [将流水线运行作业添加到实验](../add-pipelinerun-experiment.md)
