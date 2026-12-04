---
title: "选择 Gemini Enterprise Agent Platform 无服务器训练方法"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/custom-training-methods?hl=zh-cn
---

如果您要编写自己的训练代码，而不使用 AutoML，可以考虑以下几种 Gemini Enterprise Agent Platform 无服务器训练方式。本文档简要介绍运行无服务器训练的不同方法。

## Agent Platform 上的无服务器训练资源

您可以创建三种类型的 Agent Platform 资源以在 Agent Platform 上训练自定义模型：

- [自定义作业](create-custom-job.md)
- [超参数调优作业](using-hyperparameter-tuning.md)
- [训练流水线](create-training-pipeline.md)

创建自定义作业时，您需要指定 Agent Platform 运行训练代码所需的设置，包括：

- 用于单节点训练的一个工作器池 ([`WorkerPoolSpec`](../../reference/rest/v1/CustomJobSpec.md#workerpoolspec))，或用于分布式训练的多个工作器池
- 用于配置作业调度的可选设置 ([`Scheduling`](../../reference/rest/v1/CustomJobSpec.md#scheduling))、[为训练代码设置特定的环境变量](code-requirements.md#environment-variables)、[使用自定义服务账号](../general/custom-service-account.md)和[使用 VPC 网络对等互连](../general/vpc-peering.md)

在工作器池中，您可以指定以下设置：

- [机器类型和加速器](configure-compute.md)
- [工作器池运行的训练代码的配置](configure-container-settings.md)：Python 训练应用 ([`PythonPackageSpec`](../../reference/rest/v1/CustomJobSpec.md#pythonpackagespec)) 或自定义容器 ([`ContainerSpec`](../../reference/rest/v1/CustomJobSpec.md#containerspec))

[超参数调节作业](using-hyperparameter-tuning.md)具有配置额外设置，例如指标。详细了解[超参数调节](hyperparameter-tuning-overview.md)。

训练流水线用其他步骤编排无服务器训练作业或超参数调优作业，例如，在训练作业成功完成后加载数据集或将模型上传到 Agent Platform。

### 无服务器训练资源

如需查看项目中的现有训练流水线，请前往Google Cloud 控制台的 **Agent Platform** 部分中的**训练流水线**页面。

[转到“训练流水线”](https://console.cloud.google.com/agent-platform/training/training-pipelines?hl=zh-cn)

> **注意**：除了无服务器训练流水线之外，**训练流水线**页面会显示 AutoML 训练流水线。您可以使用**模型类型**列来区分两者。

要查看项目中的现有自定义作业，请转到**自定义作业**页面。

[转到“自定义作业”](https://console.cloud.google.com/agent-platform/training/custom-jobs?hl=zh-cn)

要查看项目中的现有超参数调节作业，请转到**超参数调节**页面。

[转到超参数调节](https://console.cloud.google.com/agent-platform/training/hyperparameter-tuning-jobs?hl=zh-cn)

## 预构建和自定义容器

在向 Agent Platform 提交无服务器训练作业、超参数调优作业或训练流水线之前，您需要创建一个 [Python 训练应用](create-python-pre-built-container.md)或[自定义容器](create-custom-container.md)，以定义您要在 Agent Platform 上运行的训练代码和依赖项。如果您使用 TensorFlow、PyTorch、scikit-learn 或 XGBoost 创建 Python 训练应用，则可以使用我们的预构建容器运行您的代码。如果您不确定选择哪个选项，请参阅[训练代码要求](code-requirements.md)了解详情。

## 分布式训练

您可以通过指定多个工作器池来为分布式训练配置无服务器训练作业、超参数调优作业或训练流水线：

- 使用第一个工作器池配置主副本，并将副本计数设置为 1。
- 添加更多工作器池来配置工作器副本、参数服务器副本或评估器副本（如果您的机器学习框架支持分布式训练的这些额外集群任务）。

详细了解如何[使用分布式训练](distributed-training.md)。

## 后续步骤

- 了解如何[创建永久性资源](persistent-resource-create.md)以运行无服务器训练作业。
- 请参阅[创建无服务器训练作业](create-custom-job.md)，了解如何创建无服务器训练作业，以在 Gemini Enterprise Agent Platform 上运行无服务器训练应用。
- 请参阅[创建训练流水线](create-training-pipeline.md)，了解如何创建训练流水线以在 Gemini Enterprise Agent Platform 中运行无服务器训练应用。
- 如需了解超参数调优搜索，请参阅[使用超参数调优](using-hyperparameter-tuning.md)。
