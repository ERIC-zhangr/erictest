---
title: "直观呈现和分析流水线结果"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/visualize-pipeline?hl=zh-cn
---

> 如需了解详情，请在以下某个环境中运行“构建 流水线以生成模型指标和可视化图表并比较多个流水线运行作业”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/metrics_viz_run_compare_kfp.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fpipelines%2Fmetrics_viz_run_compare_kfp.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fpipelines%2Fmetrics_viz_run_compare_kfp.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/metrics_viz_run_compare_kfp.ipynb)

借助 Agent Platform Pipelines，您可以运行使用 Kubeflow Pipelines SDK 或 TensorFlow Extended 以无服务器方式构建的机器学习 (ML) 流水线。本文档介绍如何使用 Agent Platform Pipelines 直观呈现、分析和比较流水线运行。

如需详细了解如何运行和安排流水线，请阅读[运行流水线](run-pipeline.md)指南。

## 使用 Google Cloud 控制台直观呈现流水线运行作业

按照以下说明，详细了解如何使用 Google Cloud 控制台直观呈现流水线运行作业。

1. 在 Google Cloud 控制台中打开 Agent Platform Pipelines。

   [前往 Agent Platform Pipelines](https://console.cloud.google.com/agent-platform/pipelines?project=_&hl=zh-cn)
2. 在**选择最近的项目**中，点击项目图块。
3. 点击要分析的流水线运行的运行名称。

   此时会显示流水线运行页面，其中显示流水线的运行时图。流水线的摘要会显示在**流水线运行分析**窗格中。

  - 流水线图显示流水线中的工作流步骤。
  - 流水线摘要显示流水线运行的基本信息以及此流水线运行中使用的参数。

4. 如需详细了解流水线步骤或制品，请点击运行时图中的步骤或制品。

   **流水线运行分析**窗格会显示此流水线步骤或制品的相关信息。

  - 对于流水线步骤，此信息包括执行详情、传递给步骤的输入参数以及步骤传递给流水线的所有输出参数。

    如需详细了解所选的流水线步骤，请执行以下操作：

    - 点击**查看作业**以查看作业详情。

      作业详情页面包含用于运行此步骤的机器类型、运行此步骤的容器映像以及此步骤使用的加密密钥等信息。
    - 点击**查看日志**以查看此流水线步骤生成的日志。

      此时会显示日志窗格。使用日志来帮助调试流水线的行为。

  - 对于制品，此信息包括制品的数据类型、制品的存储位置以及制品的指标。

    如需详细了解所选制品，请执行以下操作：

    - 点击工件的 **URI** 以打开 Cloud Storage 中的位置。
    - 点击**在 ML Metadata 中打开**以查看 Vertex ML Metadata 中的工件的沿袭。如需详细了解流水线工件沿袭，请参阅[跟踪流水线工件的沿袭](lineage.md)。如果您刚开始接触 Vertex ML Metadata，请阅读 [Vertex ML Metadata 简介](../ml-metadata/introduction.md)。

## 使用 Google Cloud 控制台比较多个流水线运行作业

按照以下说明，在 Google Cloud 控制台中比较多个流水线运行作业。

1. 在 Google Cloud 控制台中打开 Agent Platform Pipelines。

   [前往 Agent Platform Pipelines](https://console.cloud.google.com/agent-platform/pipelines?project=_&hl=zh-cn)
2. 选中要比较的流水线运行对应的复选框。
3. 在 Agent Platform Pipelines 菜单栏中，点击 **compare_arrows 比较**。

   此时会显示**比较各个运行作业**窗格。
4. **比较各个运行作业**窗格列出了流水线的参数和指标。

   此信息可帮助您执行分析，例如分析不同的超参数集如何影响模型的指标。

## 后续步骤

- 阅读 [Agent Platform Pipelines 简介](introduction.md)，详细了解如何编排机器学习工作流。
- 了解如何[构建机器学习流水线](build-pipeline.md)。
