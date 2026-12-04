---
title: "无服务器训练概览"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview?hl=zh-cn
---

Gemini Enterprise Agent Platform 提供托管式训练服务，可帮助您将大规模模型训练投入实际应用。您可以使用 Gemini Enterprise Agent Platform 运行
基于任何机器学习 (ML) 框架的训练应用，在
Google Cloud 基础架构上。对于以下热门机器学习框架，Gemini
Enterprise Agent Platform 还提供了集成支持，可简化模型训练和服务的准备过程：

- [PyTorch](../start/pytorch.md)
- [TensorFlow](../start/tensorflow.md)
- [scikit-learn](https://scikit-learn.org/stable/)
- [XGBoost](https://xgboost.readthedocs.io/en/stable/)

本页面介绍了 Gemini Enterprise Agent Platform 无服务器训练的优势、所涉及的工作流以及各种可用的训练选项。

### Gemini Enterprise Agent Platform 可将训练投入实际应用

将模型训练付诸实行面临着诸多挑战。这些挑战包括训练模型所需的时间和费用、管理计算基础架构所需的深厚技能，以及需要提供企业级安全性。Gemini
Enterprise Agent Platform 可应对这些挑战，同时还提供许多其他优势。

#### 全托管式计算基础架构

| ![用于模型训练的托管式基础设施](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/images/icons/managed.svg?hl=zh-cn) | Gemini Enterprise Agent Platform 上的模型训练是一项全代管式服务， 无需管理实体基础架构。您可以训练 机器学习模型，而无需预配或管理服务器。您只需为消耗的计算资源付费。 Gemini Enterprise Agent Platform also 还会处理作业日志记录、排队和监控。 |
| --- | --- |

#### 高性能

| ![在 GPU 和 TPU 上进行高性能模型训练](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/images/icons/performance.svg?hl=zh-cn) | Gemini Enterprise Agent Platform 训练作业针对机器学习模型训练进行了优化，与直接在 Google Kubernetes Engine (GKE) 集群上运行训练应用相比，可提供更快的性能。您还可以使用 找出并调试训练作业中的性能瓶颈，方法是使用 Cloud Profiler。 |
| --- | --- |

#### 分布式训练

| ![跨多个节点进行分布式模型训练](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/images/icons/distributed.svg?hl=zh-cn) | [Reduction Server](https://cloud.google.com/blog/topics/developers-practitioners/optimize-training-performance-reduction-server-vertex-ai?hl=zh-cn) 是 Gemini Enterprise Agent Platform 中的全缩减算法，可以提高吞吐量并缩短在 NVIDIA 图形处理器 (GPU) 上进行多节点分布式训练的延迟时间。这种优化有助于减少完成大型训练作业的时间 和费用。 |
| --- | --- |

#### 超参数优化

| ![模型训练的超参数调优](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/images/icons/hptuning.svg?hl=zh-cn) | [超参数调节作业](hyperparameter-tuning-overview.md) 使用不同的 超参数值运行训练应用的多次试验。您指定要测试的值范围， Gemini Enterprise Agent Platform 会在该范围内为您的模型发现最佳值。 |
| --- | --- |

#### 企业级安全

| ![用于模型训练的企业安全功能](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/images/icons/security.svg?hl=zh-cn) | Gemini Enterprise Agent Platform 提供以下企业级安全功能： - [VPC 对等互连](../general/vpc-peering.md)，以限制网络访问。 - [VPC Service Controls](../general/vpc-service-controls.md)，用于降低数据渗漏风险。 - [客户管理的加密密钥](../general/cmek.md)，可帮助您满足与数据保护相关的特定合规性或监管要求。 - [Identity and Access Management](../general/access-control.md)，用于对服务账号访问权限进行精细控制。 - 使用单租户项目边界进行数据隔离。 |
| --- | --- |

#### 机器学习操作 (MLOps) 集成

| ![适用于工作流的 MLOps 工具和功能](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/images/icons/mlops.svg?hl=zh-cn) | Gemini Enterprise Agent Platform 提供了一套 [集成的 MLOps 工具](../start/introduction-mlops.md)和功能 ，可用于以下用途： - 编排端到端机器学习工作流。 - 执行特征工程。 - 运行实验。 - 管理和迭代模型。 - 跟踪机器学习元数据。 - 监控和评估模型质量。 |
| --- | --- |

## 无服务器训练的工作流

下图简要介绍了 Gemini Enterprise Agent Platform 上的无服务器训练工作流。以下部分详细介绍了每个步骤。

![自定义训练的工作流](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/images/custom-training-workflow.png?hl=zh-cn)

### 加载和准备训练数据

如需获得最佳性能和支持，请使用以下 Google Cloud 服务之一作为数据源：

- [Cloud Storage](cloud-storage-file-system.md)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs/introduction?hl=zh-cn)
- 高性能文件系统，例如 [NFS 共享（位于 Google Cloud](train-nfs-share.md)）使用
  [Google Cloud NetApp Volumes](https://docs.cloud.google.com/netapp/volumes/docs/discover/overview?hl=zh-cn) 或
  [Filestore](https://docs.cloud.google.com/filestore/docs/overview?hl=zh-cn) 等服务。

如需比较这些服务，请参阅
[数据准备概览](data-preparation-overview.md)。

在使用训练流水线训练模型时，您还可以指定
[Gemini Enterprise Agent Platform 托管式数据集](using-managed-datasets.md)
作为数据源。使用相同的数据集训练自定义模型和
AutoML 模型，您可以比较这两个模型的性能。

### 准备训练应用

如需准备训练应用以在 Gemini Enterprise Agent Platform 上使用，请执行以下操作：

- 遵循 Gemini Enterprise Agent Platform 训练代码最佳实践。
- 确定要使用的容器映像类型。
- 根据所选的容器映像类型，将训练应用封装为受支持的格式。

#### 遵循训练代码最佳实践

您的训练应用应遵循
[Gemini Enterprise Agent Platform 训练代码最佳实践](code-requirements.md#requirements_for_all_custom_training_code)。
这些最佳实践与训练应用执行以下操作的能力相关：

- 访问 Google Cloud 服务
- 加载输入数据。
- 为实验跟踪启用自动日志记录功能。
- 导出模型工件。
- 使用 Gemini Enterprise Agent Platform 的环境变量。
- 确保对虚拟机重启具有恢复能力。

#### 选择容器类型

Gemini Enterprise Agent Platform 会在
[Docker 容器映像](https://www.docker.com/resources/what-container/)中运行您的训练应用。
Docker
容器映像是一个独立的软件包，其中包含代码和所有依赖项，几乎可以在任何计算环境中运行。您可以指定要使用的[预构建容器映像](pre-built-containers.md)的 URI，也可以创建和上传预装了训练应用和依赖项的[自定义容器映像](containers-overview.md)。

下表显示了预构建容器映像与自定义容器映像之间的区别：

| 规格 | 预构建的容器映像 | 自定义容器映像 |
| --- | --- | --- |
| **机器学习框架** | 每个容器映像都针对特定的机器学习框架。 | 使用任意机器学习框架或不使用任何机器学习框架。 |
| **机器学习框架版本** | 每个容器映像都针对特定的机器学习框架版本。 | 使用任何机器学习框架版本，包括次要版本和每夜版。 |
| **应用依赖项** | 机器学习框架的常见依赖项已预安装。您可以指定要在训练应用中安装的其他依赖项。 | 预安装训练应用所需的依赖项。 |
| **应用交付格式** | - Python 源分发。 - 单个 Python 文件。 | 在自定义容器映像中预安装训练应用。 |
| **设置难易度** | 低 | 高 |
| **建议用于** | 基于机器学习框架和框架版本的 Python 训练应用，这些框架和框架版本有可用的预构建容器映像。 | - 自定义和控制功能更强大。 - 非 Python 训练应用。 - 专用或自定义依赖项。 - 使用没有可用预构建容器映像的机器学习框架或框架版本的训练应用。 |

#### 封装训练应用

确定要使用的容器映像类型后，请根据容器映像类型将训练应用打包为以下格式之一：

- **用于预构建容器的单个 Python 文件**

  将训练应用编写为单个 Python 文件，并使用
  [Agent Platform SDK for Python](../python-sdk/use-python-sdk.md) 创建
  `CustomJob` 或 `CustomTrainingJob` 类。该 Python 文件会打包到 Python
  源分发包中，并安装到预构建的容器映像中。
  将训练应用作为单个 Python 文件交付适合用于原型设计。对于正式版训练应用，您可能需要将训练应用整理到多个文件中。
- **用于预构建容器的 Python 源代码发行版**

  [将训练应用打包](create-python-pre-built-container.md)
  到一个或多个 Python 源分发中，并将其上传到
  Cloud Storage 存储桶。当您创建训练作业时，Gemini
  Enterprise Agent Platform 会将源分发安装到预构建的容器映像。
- **自定义容器映像**

  [创建您自己的 Docker 容器映像](create-custom-container.md)，该映像预安装了训练应用和依赖项，并将其上传到 Artifact Registry。如果训练应用是使用 Python 编写的，则可以[使用一条 Google Cloud CLI 命令执行这些步骤](create-custom-job.md#create_custom_job-gcloud)。

### 配置训练作业

Gemini Enterprise Agent Platform 训练作业会执行以下任务：

- 预配一个（单节点训练）或多个（分布式训练）虚拟机 (VM)。
- 在预配的虚拟机上运行容器化训练应用。
- 在训练作业完成后删除虚拟机。

Gemini Enterprise Agent Platform 提供
[三种类型的训练作业](custom-training-methods.md)
，用于运行训练应用：

- **[自定义作业](create-custom-job.md)**

  自定义作业 ([`CustomJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob?hl=zh-cn)) 会运行您的训练应用。如果您使用的是预构建的容器映像，则模型工件会输出到指定的 Cloud Storage 存储桶。对于自定义容器映像，您的训练应用还可以将模型工件输出到其他位置。
- **[超参数调节作业](hyperparameter-tuning-overview.md)**

  超参数调节作业 ([`HyperparameterTuningJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.HyperparameterTuningJob?hl=zh-cn)) 使用不同的超参数值运行训练应用的多次试验，直到生成具有最佳性能的超参数值的模型工件。您可以指定要测试的超参数值范围以及要优化的指标。
- **[训练流水线](create-training-pipeline.md)**

  训练流水线
  ([`CustomTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomTrainingJob?hl=zh-cn))
  会运行自定义作业或超参数调节作业，并可选择将模型工件导出到 Gemini Enterprise Agent Platform 以创建模型资源。您可以指定 Gemini Enterprise Agent Platform
  托管式数据集作为数据源。

创建训练作业时，请指定用于运行训练应用的计算资源并配置容器设置。

#### 计算配置

[指定要用于训练作业的](configure-compute.md)计算资源。Gemini Enterprise Agent Platform 支持单节点训练（其中
训练作业在一个虚拟机上运行）和
[分布式训练](distributed-training.md)（其中训练
作业在多个虚拟机上运行）。

您可以为训练作业指定的计算资源如下：

- **虚拟机机器类型**

  不同的机器类型提供不同的 CPU、内存大小和带宽。
- **图形处理单元 (GPU)**

  您可以向 A2 或 N1 类型的虚拟机添加一个或多个 GPU。如果您的训练应用旨在使用 GPU，则添加 GPU 可以显著提高性能。
- **张量处理单元 (TPU)**

  TPU 专为加快机器学习工作负载速度而设计。
  使用 TPU 虚拟机进行训练时，您只能指定一个工作器池。该工作器池只能有一个副本。
- **启动磁盘**

  您可以使用 SSD（默认）或 HDD 作为启动磁盘。如果您的训练应用对磁盘执行读写操作，使用 SSD 可以提高性能。您还可以根据训练应用写入磁盘的临时数据量，指定启动磁盘的大小。启动磁盘的大小可以介于 100 GiB（默认）到 64,000 GiB 之间。工作器池中的所有虚拟机均必须使用相同类型和大小的启动磁盘。

#### 容器配置

您需要进行的[容器配置](configure-container-settings.md)取决于您是使用预构建容器映像还是自定义容器映像。

- **预构建的容器配置：**

  - 指定您要使用的预构建容器映像的 URI。
  - 如果您的训练应用是作为 Python 源分发软件包打包的，请指定该软件包所在的 Cloud Storage URI。
  - 指定训练应用的入口点模块。
  - 可选：指定要传递给训练应用入口点模块的命令行参数列表。

- **自定义容器配置：**

  - 指定自定义容器映像的 URI，该 URI 可以是来自 Artifact Registry 或 Docker Hub 的 URI。
  - **可选**：替换容器映像中的 `ENTRYPOINT` 或 `CMD` 说明。

### 创建训练作业

准备好数据和训练应用后，请通过创建以下训练作业之一来运行训练应用：

- [创建自定义作业](create-custom-job.md)。
- [创建超参数调节作业](using-hyperparameter-tuning.md)。
- [创建训练流水线](create-training-pipeline.md)。

如需创建训练作业，您可以使用 Google Cloud 控制台、Google Cloud CLI、
Agent Platform SDK for Python 或 Agent Platform API。

### （可选）将模型工件导入 Gemini Enterprise Agent Platform

您的训练应用可能会将一个或多个模型工件输出到指定位置，通常是 Cloud Storage 存储桶。在 Gemini Enterprise Agent Platform 中从模型工件获得
推理结果之前，您必须先
[将模型工件导入 Gemini Enterprise Agent Platform Model Registry](exporting-model-artifacts.md)。

与用于训练的容器映像一样，Gemini Enterprise Agent Platform 可让您选择使用
[预构建](../predictions/pre-built-containers.md)或
[自定义](../predictions/custom-container-requirements.md)容器映像来进行
推理。如果您的机器学习框架和框架版本已提供推理专用的预构建容器映像，我们建议您使用预构建容器映像。

## 后续步骤

- 从模型[获取推理结果](../predictions.md)。
- [评估模型](../evaluation/introduction.md)。
- 试用 [Hello 无服务器训练](../tutorials/image-classification-custom.md)
  教程，了解在 Gemini Enterprise Agent Platform 上训练 TensorFlow Keras 图片
  分类模型的分步说明。
