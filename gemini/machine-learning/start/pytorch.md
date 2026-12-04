---
title: "PyTorch 集成"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/pytorch?hl=zh-cn
---

> 如需查看 PyTorch 集成示例，
> 请在以下任一环境中运行“训练、调整和部署 PyTorch 文本情感分类模型”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/training/pytorch-text-sentiment-classification-custom-train-deploy.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftraining%2Fpytorch-text-sentiment-classification-custom-train-deploy.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftraining%2Fpytorch-text-sentiment-classification-custom-train-deploy.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/training/pytorch-text-sentiment-classification-custom-train-deploy.ipynb)

本页面介绍了 Gemini Enterprise Agent Platform 的 PyTorch 集成，并提供了一些介绍如何在 Gemini Enterprise Agent Platform 上使用 PyTorch 的资源。Gemini Enterprise Agent Platform 的 PyTorch 集成可让您更轻松地在生产环境中训练、部署和编排 PyTorch 模型。

## 在笔记本中运行代码

Agent Platform 提供了两个在笔记本中运行代码的选项：Colab Enterprise 和 Gemini Enterprise Agent Platform Workbench。
如需详细了解这些选项，请参阅
[选择笔记本解决方案](../../notebooks/workbench/notebook-solution.md)。

## 用于训练的预构建容器

Gemini Enterprise Agent Platform 为模型训练提供预构建的 Docker 容器映像。
这些容器按机器学习框架和框架版本进行组织，并包含您可能想要在训练代码中使用的通用依赖项。如需了解哪些 PyTorch 版本具有预构建训练容器以及如何使用预构建训练容器来训练模型，请参阅[自定义训练的预构建容器](../training/pre-built-containers.md#pytorch)。

## 用于提供推理的预构建容器

Gemini Enterprise Agent Platform 提供预构建的 Docker 容器映像，以同时提供批量推理和在线推理。
这些容器按机器学习框架和框架版本进行组织，并包含您可能想要在推理代码中使用的通用依赖项。如需了解哪些 PyTorch 版本具有预构建推理容器，以及如何使用预构建推理容器来提供模型，请参阅[自定义训练的预构建容器](../predictions/pre-built-containers.md)。

## 分布式训练

您可以在 Gemini Enterprise Agent Platform 上运行 PyTorch 模型的分布式训练。对于多工作器训练，您可以使用 Reduction Server 进一步优化性能，以实现全缩减集体操作。如需详细了解
Gemini Enterprise Agent Platform 上的分布式训练，请参阅
[分布式训练](../training/distributed-training.md)。

## 在 Gemini Enterprise Agent Platform 上使用 PyTorch 的资源

如需了解详情并开始在 Gemini Enterprise Agent Platform 中使用 PyTorch，请参阅以下资源：

- [如何在 Gemini Enterprise Agent Platform 上训练和调整 PyTorch 模型](https://cloud.google.com/blog/topics/developers-practitioners/pytorch-google-cloud-how-train-and-tune-pytorch-models-vertex-ai?hl=zh-cn)：
  了解如何使用 [Gemini Enterprise Agent Platform Training](../training/overview.md)
  通过 PyTorch 构建和训练情感文本分类模型，以及如何使用
  [Gemini Enterprise Agent Platform Hyperparameter Tuning](../training/using-hyperparameter-tuning.md)
  来调整 PyTorch 模型的超参数。
- [如何在 Gemini Enterprise Agent Platform 上部署 PyTorch 模型](https://cloud.google.com/blog/topics/developers-practitioners/pytorch-google-cloud-how-deploy-pytorch-models-vertex-ai?hl=zh-cn)：
  通过将模型工件部署到
  [Vertex AI Inference](../predictions.md) 服务，演示如何使用
  [TorchServe](https://pytorch.org/serve/) 作为自定义容器来部署 Pytorch 模型。
- [在 Agent Platform Pipelines 上编排 PyTorch 机器学习工作流](https://cloud.google.com/blog/topics/developers-practitioners/orchestrating-pytorch-ml-workflows-vertex-ai-pipelines?hl=zh-cn)：
  了解如何使用
  Agent Platform Pipelines 构建和编排机器学习流水线，以便在 Google Cloud Gemini Enterprise Agent Platform 上训练和部署
  [PyTorch 模型](../pipelines/introduction.md)。
- [在 Kubeflow Pipelines 和 Vertex Pipelines 上使用 PyTorch 的可扩缩机器学习工作流](https://cloud.google.com/blog/topics/developers-practitioners/scalable-ml-workflows-using-pytorch-kubeflow-pipelines-and-vertex-pipelines?hl=zh-cn)：
  查看 OSS
  [Kubeflow Pipelines](https://www.kubeflow.org/docs/components/pipelines/)（Kubeflow 项目的一部分）和
  [Agent Platform Pipelines](../pipelines/introduction.md)上基于 [PyTorch](https://pytorch.org/) 的机器学习
  工作流的示例。我们分享
  [添加到 Kubeflow Pipelines 的新的 PyTorch 内置组件](https://github.com/kubeflow/pipelines/tree/master/components/PyTorch/pytorch-kfp-components)
  。
- [在 Agent Platform 上使用预构建容器提供 PyTorch 图片模型： 此笔记本使用预构建的 PyTorch 服务图片在 Agent Platform](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/prediction/pytorch_image_classification_with_prebuilt_serving_containers.ipynb)上部署 PyTorch 图片分类模型。

## 后续步骤

- 教程：使用 Gemini Enterprise Agent Platform 通过 Google Cloud 控制台在 Gemini Enterprise Agent Platform 的某个预构建容器环境中训练 PyTorch 图片
  分类模型。

  ---

  如需在
   Google Cloud 控制台中直接遵循有关此任务的分步指导，请点击**操作演示**:

  [操作演示](https://console.cloud.google.com/?walkthrough_id=vertex-pytorch-custom-training&hl=zh-cn)

  ---
