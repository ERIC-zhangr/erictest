---
title: "TensorFlow 集成"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/tensorflow?hl=zh-cn
---

本页面介绍了 Gemini Enterprise Agent Platform 的 TensorFlow 集成，并提供了一些介绍如何在 Gemini Enterprise Agent Platform 上使用 TensorFlow 的资源。Gemini Enterprise Agent Platform 的 TensorFlow 集成可让您更轻松地在生产环境中训练、部署和编排 TensorFlow 模型。

## 在笔记本中运行代码

Agent Platform 提供了两个在笔记本中运行代码的选项：Colab Enterprise 和 Gemini Enterprise Agent Platform Workbench。
如需详细了解这些选项，请参阅
[选择笔记本解决方案](../../notebooks/workbench/notebook-solution.md)。

## 用于训练的预构建容器

Gemini Enterprise Agent Platform 为模型训练提供预构建的 Docker 容器映像。
这些容器按机器学习框架和框架版本进行组织，并包含您可能想要在训练代码中使用的通用依赖项。

如需了解哪些 TensorFlow 版本具有预构建训练容器以及如何使用预构建训练容器训练模型，请参阅[自定义训练的预构建容器](../training/pre-built-containers.md#tensorflow)。

## 分布式训练

您可以在 Gemini Enterprise Agent Platform 上运行 TensorFlow 模型的分布式训练。对于多工作器训练，您可以使用 Reduction Server 进一步优化性能，以实现全缩减集体操作。如需详细了解
Gemini Enterprise Agent Platform 上的分布式训练，请参阅
[分布式训练](../training/distributed-training.md)。

## 用于推理的预构建容器

与用于训练的预构建容器类似，Gemini Enterprise Agent Platform 提供预构建的容器映像，以从您在 Gemini Enterprise Agent Platform 内部或外部创建的 TensorFlow 模型提供推理和说明。这些映像提供 HTTP 推理服务器，您可以使用这些服务器以最少的配置处理推理。

如需了解哪些 TensorFlow 版本具有预构建训练容器以及如何使用预构建训练容器训练模型，请参阅[自定义训练的预构建容器](../predictions/pre-built-containers.md#tensorflow)。

### 优化的 TensorFlow 运行时

> **预览**
>
>
>
>
> [此产品或功能受服务专用条款的“通用服务条款”部分中的“正式发布前产品条款”的约束。](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)非正式版产品和功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅
> [发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

[优化的 TensorFlow 运行时使用模型优化和新的专有 Google 技术来提高推理速度并降低推理费用，与适用于 TensorFlow 的 Gemini Enterprise Agent Platform 标准预构建推理容器相比。](../predictions/optimized-tensorflow-runtime.md)

## TensorFlow Cloud Profiler 集成

使用 Gemini Enterprise Agent Platform 的 TensorFlow Cloud Profiler 集成来监控和优化训练作业的性能，以更低的费用更快地训练模型。TensorFlow Cloud Profiler 可帮助您了解训练操作的资源消耗情况，以便您找出并消除性能瓶颈。

如需详细了解 Agent Platform
TensorFlow Cloud Profiler，请参阅[使用 Profiler 分析模型训练性能 。](../training/tensorboard-profiler.md)

## 在 Gemini Enterprise Agent Platform 上使用 TensorFlow 的资源

如需了解详情并开始使用 Gemini Enterprise Agent Platform 中的 TensorFlow，请参阅以下资源。

- [原型设计到 生产环境](https://www.youtube.com/playlist?list=PLIivdWyY5sqJAyUJbbsc8ZyGLNT4isnuB&hl=zh-cn):
  一个视频系列，提供了在 Gemini Enterprise Agent Platform 上开发和
  部署自定义 TensorFlow 模型的端到端示例。
- [在 Gemini Enterprise Agent Platform 上使用 Reduction Server 优化训练性能： 一篇博文，介绍了如何使用 Reduction Server](https://cloud.google.com/blog/topics/developers-practitioners/optimize-training-performance-reduction-server-vertex-ai?hl=zh-cn)优化 Gemini Enterprise Agent Platform 上的分布式训练。
- [如何在 Gemini Enterprise Agent Platform](https://cloud.google.com/blog/topics/developers-practitioners/how-optimize-training-performance-tensorflow-profiler-vertex-ai?hl=zh-cn)上使用
  TensorFlow Cloud Profiler 优化训练性能：
  一篇博文，介绍了如何使用 Gemini Enterprise Agent Platform TensorFlow Cloud Profiler 来识别训练作业中的性能瓶颈。
- [具有特征 过滤](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/prediction/custom_batch_prediction_feature_filter.ipynb)的自定义模型批量预测：
  一个笔记本教程，介绍了如何使用 Python 版 Agent Platform SDK 训练自定义表格分类模型，以及使用
  特征过滤执行批量推理。
- [Agent Platform Pipelines：使用预构建的 Google Cloud 流水线组件](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/custom_model_training_and_batch_prediction.ipynb)进行自定义训练：
  一个笔记本教程，介绍了如何将 Gemini Enterprise Agent Platform Pipelines 与
  预构建的 Google Cloud 流水线组件搭配使用以进行自定义训练。
- [在同一虚拟机上共同托管 TensorFlow 模型以进行 预测](https://codelabs.developers.google.com/vertex-cohost-prediction?hl=zh-cn#0)：
  一个 Codelab，介绍了如何在
  Gemini Enterprise Agent Platform 中使用共同托管模型功能在同一虚拟机上托管多个模型以进行在线
  推理。
