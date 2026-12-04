---
title: "Gemini Enterprise Agent Platform 实验简介"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/intro-vertex-ai-experiments?hl=zh-cn
---

> 如需查看 Agent Platform Experiments 使用入门示例，请在以下任一环境中运行“ 使用入门”笔记本：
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

Gemini Enterprise Agent Platform Experiments 工具可帮助您跟踪和分析不同的模型架构、超参数和训练环境，继而跟踪实验运行的各个步骤、输入和输出。Gemini Enterprise Agent Platform Experiments 还可以评估您的模型在测试数据集上以及在训练运行期间的总体性能。之后，您便可以根据这些信息，为特定的使用场景选择最适合的模型。

实验运行作业不会产生额外费用。您只需为实验期间使用的资源付费，具体请参阅 [Gemini Enterprise Agent Platform 价格](../../generative-ai/pricing.md)。

| 您想要执行什么操作？ | 查看笔记本示例 |
| --- | --- |
| 跟踪指标和参数 | [比较模型](user-journey/uj-compare-models.md) |
| 跟踪实验沿袭 | [模型训练](user-journey/uj-model-training.md) |
| 跟踪流水线运行作业 | [比较流水线运行作业](user-journey/uj-compare-pipeline-runs.md) |

## 跟踪步骤、输入和输出

借助 Agent Platform Experiments，您可以跟踪：

- 实验运行作业的步骤，例如预处理、训练
- 输入，例如算法、参数、数据集，
- 这些步骤的输出，例如模型、检查点、指标。

然后，您可以找出哪些项有效、哪些项无效，并确定进一步的实验途径。

如需查看用户体验历程示例，请查看：

- [模型训练](user-journey/uj-model-training.md)
- [比较模型](user-journey/uj-compare-models.md)

## 分析模型性能

借助 Agent Platform Experiments，您可以跟踪和评估训练运行期间模型针对测试数据集的总体表现情况。此功能可帮助您了解模型的性能特征：特定模型的整体表现、模型的缺陷以及模型的优势。

如需查看用户体验历程示例，请查看：

- [比较流水线运行作业](user-journey/uj-compare-pipeline-runs.md)
- [比较模型](user-journey/uj-compare-models.md)

## 比较模型性能

借助 Agent Platform Experiments，您可以跨实验运行作业对多个模型进行分组和比较。每个模型都有自己的指定参数、建模技术、架构和输入。此方法有助于选择最佳模型。

如需查看用户体验历程示例，请查看：

- [比较流水线运行作业](user-journey/uj-compare-pipeline-runs.md)
- [比较模型](user-journey/uj-compare-models.md)

## 搜索实验

Google Cloud 控制台提供实验的集中视图、实验运行的跨板块视图以及每个运行的详细信息。Python 版 Agent Platform SDK 提供 API 来使用实验、实验运行、实验运行参数、指标和制品。

Agent Platform Experiments 以及 [Gemini Enterprise Agent Platform ML Metadata](../ml-metadata/introduction.md) 提供了查找实验中跟踪的工件的方法。这样，您就可以快速查看工件的沿袭以及运行中的步骤使用和生成的工件。

## 支持范围

Gemini Enterprise Agent Platform Experiments 支持使用 Gemini Enterprise Agent Platform 自定义训练、Gemini Enterprise Agent Platform Workbench 笔记本、Notebooks 和大多数机器学习框架中的所有 Python 机器学习框架开发模型。对于某些机器学习框架（例如 TensorFlow），Gemini Enterprise Agent Platform Experiments 提供与框架的深度集成，从而实现自动化的用户体验。对于其他机器学习框架，Gemini Enterprise Agent Platform Experiments 提供了一个框架中立的 Agent Platform SDK for Python 供您使用。（请参阅适用于 TensorFlow、scikit-learn、PyTorch、XGBoost 的[预构建容器](../training/pre-built-containers.md)。）

## 数据模型和概念

Gemini Enterprise Agent Platform Experiments 是 [Agent Platform ML Metadata](../ml-metadata/introduction.md) 中的上下文，一个实验可以包含 n 个流水线运行作业以及 n 个实验运行作业。实验运行作业包含参数、摘要指标、时序指标以及 [`PipelineJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PipelineJob?hl=zh-cn)、[`Artifact`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Artifact?hl=zh-cn) 和 [`Execution`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Execution?hl=zh-cn) Gemini Enterprise Agent Platform 资源。
[Vertex AI TensorBoard](tensorboard-introduction.md) 是开源 TensorBoard 的代管式版本，用于时序指标存储。您可以在[Google Cloud 控制台](../pipelines/visualize-pipeline.md#visualize_pipeline_runs_using)中查看流水线运行作业的执行和制品。

## Agent Platform 实验条款

### 实验、实验运行作业和流水线运行作业

##### **实验**

- 实验是一个上下文，其中包含流水线运行作业以及一组 n 个实验运行作业，用户可以在其中集中调查不同的配置，如输入工件或超参数。

 请参阅[创建实验](create-experiment.md)。

##### **实验运行作业**

- Vertex AI Experiments 实验中的特定可跟踪执行，用于记录输入（例如算法、参数和数据集）和输出（例如模型、检查点和指标），以监控和比较机器学习开发迭代。如需了解详情，请参阅[创建和管理实验运行作业](https://cloud.google.com/vertex-ai/docs/experiments/create-manage-exp-run?hl=zh-cn)。

请参阅[创建和管理实验运行作业](create-manage-exp-run.md)。

##### **流水线运行作业**

- 一个实验可以关联一个或多个 Vertex PipelineJob，其中每个 PipelineJob 均表示为一个单独的运行作业。在此上下文中，运行作业的参数由 PipelineJob 的参数推断。指标从该 PipelineJob 生成的 system.Metric 工件推断。运行作业的工件从该 PipelineJob 生成的工件推断。

一个或多个 Gemini Enterprise Agent Platform [`PipelineJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PipelineJob?hl=zh-cn) 资源可以与 [`ExperimentRun`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ExperimentRun?hl=zh-cn) 资源相关联。
在此上下文中，不会推断参数、指标和工件。

请参阅[将流水线与实验关联](add-pipelinerun-experiment.md)。

### 参数和指标

请参阅[记录参数](log-data.md#parameters)。

##### **摘要指标**

- 摘要指标是实验运行作业中每个指标键的单一值。例如，实验的测试准确率是在训练结束时根据测试数据集计算得出的，可以作为单一值摘要指标捕获。

请参阅[记录摘要指标](log-data.md#summary-metrics)。

##### **时序指标**

- 时序指标是纵向指标值，其中每个值表示运行作业的训练例程部分中的一步。时序指标存储在 Vertex AI TensorBoard 中。Vertex AI Experiments 存储对 Vertex TensorBoard 资源的引用。

请参阅[记录时序指标](log-data.md#time-series-metrics)。

### 资源类型

##### **流水线作业**

- 流水线作业或流水线运行对应于 Vertex AI API 中的 PipelineJob 资源。它是机器学习流水线定义的执行实例，定义为一组通过输入输出依赖项相互关联的机器学习任务。

##### **工件**

- 工件是机器学习工作流生成和使用的离散实体或数据块。工件的示例包括数据集、模型、输入文件和训练日志。

Agent Platform Experiments 让您可以使用架构来定义工件类型。例如，支持的架构类型包括 `system.Dataset`、`system.Model` 和 `system.Artifact`。如需了解详情，请参阅[系统架构](../ml-metadata/system-schemas.md)。

## 笔记本教程

- [开始使用 Agent Platform Experiments](user-journey/uj-get-started-vertex-ai-experiments.md)

## 后续步骤

- [设置以开始使用 Vertex AI Experiments](setup.md)
