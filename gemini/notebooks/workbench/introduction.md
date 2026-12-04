---
title: "Agent Platform Workbench 简介"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/introduction?hl=zh-cn
---

Gemini Enterprise Agent Platform Workbench 实例是基于 Jupyter 笔记本的开发环境，适用于整个数据科学工作流。您可以从 Agent Platform Workbench 实例的 Jupyter 笔记本中与 Gemini Enterprise Agent Platform 和其他 Google Cloud 服务进行交互。

借助 Agent Platform Workbench 集成和功能，您可以更轻松地访问数据、更快地处理数据、安排笔记本运行等。

Agent Platform Workbench 实例预封装了 [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/overview.html)，并预安装了深度学习软件包套件，并且都支持 TensorFlow 和 PyTorch 框架。您可以配置仅限 CPU 的实例或支持 GPU 的实例。

Agent Platform Workbench 实例支持与 [GitHub](https://github.com/) 代码库同步。

Agent Platform Workbench 实例受 Google Cloud 身份验证和授权功能的保护。

## 数据的访问权限

您无需离开 JupyterLab 界面即可访问数据。

在 Agent Platform Workbench 实例上的 JupyterLab 导航菜单中，您可以使用 Cloud Storage 集成来浏览您有权访问的数据和其他文件。请参阅[从 JupyterLab 访问 Cloud Storage 存储桶和文件](instances/cloud-storage.md)。

您还可以使用 BigQuery 集成功能浏览您有权访问的表、编写查询、预览结果以及将数据加载到笔记本中。请参阅[从 JupyterLab 查询 BigQuery 表中的数据](instances/bigquery.md)。

## 执行笔记本运行

使用执行程序将笔记本文件作为一次性执行来运行或按时间表来运行。选择要在其中运行执行的特定环境和硬件。您的笔记本代码将在 Agent Platform 自定义训练上运行，这样可让您更轻松地执行分布式训练、优化超参数或安排持续训练作业。

您可以在执行中使用参数，以便对每次运行进行特定更改。例如，您可以指定使用其他数据集、更改模型的学习速率，或更改模型的版本。

您还可以将笔记本设置为定期运行。即使您的实例已关停，Gemini Enterprise Agent Platform Workbench 也会运行您的笔记本文件并保存结果以供您查看并与他人分享。请参阅[安排笔记本运行](instances/schedule-notebook-run-quickstart.md)。

## 共享数据分析

执行的笔记本运行存储在 Cloud Storage 存储桶中，因此您可以通过授予对结果的访问权限来共享您的数据分析。请参阅[关于执行笔记本运行的上一部分](../../index.md#executor)。

## 保护您的实例

以下部分介绍了可帮助您保护 Agent Platform Workbench 实例安全的受支持功能。

### VPC

您可以使用默认的 Google 管理的网络部署 Agent Platform Workbench 实例，该网络使用默认 VPC 网络和子网。您也可以不使用默认网络，而是指定用于实例的 VPC 网络。

如需在服务边界内使用 Agent Platform Workbench，请参阅[在服务边界内使用 Agent Platform Workbench 实例](instances/service-perimeter.md)。

### 客户管理的加密密钥 (CMEK)

默认情况下， Google Cloud 会使用 Google 管理的加密密钥自动[加密静态数据](https://docs.cloud.google.com/docs/security/encryption/default-encryption?hl=zh-cn)。如果您对保护数据的密钥有特定的合规性或监管要求，则可以将客户管理的加密密钥 (CMEK) 用于 Gemini Enterprise Agent Platform Workbench 实例。
如需了解详情，请参阅[客户管理的加密密钥](instances/cmek.md)。

### 机密计算

您可以使用机密计算来加密使用中的数据。如需使用机密计算，您可以在创建 Agent Platform Workbench 实例时启用机密虚拟机服务。如需开始使用该功能，请参阅[创建启用机密计算功能的实例](instances/create-confidential-computing.md)。

## 空闲实例自动关停

为帮助管理费用，默认情况下，Agent Platform Workbench 实例在空闲指定时间段后会关停。您可以更改时长或关闭此功能。如需了解详情，请参阅[空闲实例关停](instances/idle-shutdown.md)。

## 添加 conda 环境

Agent Platform Workbench 实例使用基于 conda 环境的[内核](https://jupyterlab.readthedocs.io/en/stable/user/documents_kernels.html)。您可以将 conda 环境添加到 Agent Platform Workbench 实例，该环境在实例的 JupyterLab 界面中显示为内核。

添加 conda 环境后，您便可以使用默认的 Agent Platform Workbench 实例中没有的内核。例如，您可以为 R 和 Apache Beam 添加 conda 环境。或者，您可以为特定旧版可用框架（例如 TensorFlow、PyTorch 或 Python）添加 conda 环境。

如需了解详情，请参阅[添加 conda 环境](instances/add-environment.md)。

## 自定义容器

您可以基于自定义容器创建 Agent Platform Workbench 实例。从 Google 提供的基础容器映像入手，并根据您的需求进行修改。然后，根据您的自定义容器创建实例。

如需了解详情，请参阅[使用自定义容器创建实例](instances/create-custom-container.md)。

## Managed Service for Apache Spark 集成

您可以通过在 Managed Service for Apache Spark 集群上运行笔记本来快速处理数据。设置集群后，您可以在不离开 JupyterLab 界面的情况下在集群中运行笔记本文件。如需了解详情，请参阅[创建启用了 Managed Service for Apache Spark 的实例](instances/create-dataproc-enabled.md)。

## 预留虚拟机资源

使用 [Compute Engine 预留](https://docs.cloud.google.com/compute/docs/instances/reservations-overview?hl=zh-cn)，来高度确保 Agent Platform Workbench 实例具有运行所需的足够的虚拟机 (VM) 资源。

预留是 Compute Engine 的一项功能。它们有助于确保您随时可以使用资源来创建具有相同硬件（内存和 vCPU）和可选资源（GPU 和本地 SSD 磁盘）的虚拟机。

如需了解详情，请参阅[使用预留](instances/reservations.md)。

## 使用第三方凭据创建实例

您可以使用员工身份联合提供的第三方凭据创建和管理 Gemini Enterprise Agent Platform Workbench 实例。员工身份联合使用外部身份提供方 (IdP) 通过代理为一组用户授予对 Agent Platform Workbench 实例的访问权限。

通过向 Agent Platform Workbench 实例的服务账号分配[员工池主账号](https://docs.cloud.google.com/iam/docs/workforce-identity-federation?hl=zh-cn#representing-workforce-users)，即可授予对 Agent Platform Workbench 实例的访问权限。

如需了解详情，请参阅[使用第三方凭据创建实例](instances/create-third-party-instance.md)。

## Agent Platform Workbench 实例的标记

Agent Platform Workbench 实例的底层虚拟机是 Compute Engine 虚拟机。您可以通过 Agent Platform Workbench 实例的 Compute Engine 虚拟机向该实例添加和管理资源标记。

创建 Agent Platform Workbench 实例时，Agent Platform Workbench 会附加 Compute Engine 资源标记 `vertex-workbench-instances:prod=READ_ONLY`。此资源标记仅用于内部用途。

如需详细了解如何管理 Compute Engine 实例的标记，请参阅[管理资源标记](https://docs.cloud.google.com/compute/docs/tag-resources?hl=zh-cn)。

## 限制

在规划项目时，请考虑 Agent Platform Workbench 实例的以下限制：

- 不支持第三方 JupyterLab 扩展程序。
- 使用 [Access Context Manager](https://docs.cloud.google.com/access-context-manager/docs/create-basic-access-level?hl=zh-cn#corporate-network-example) 和 [Chrome 企业进阶版](https://docs.cloud.google.com/chrome-enterprise-premium/docs/access-levels?hl=zh-cn)通过情境感知访问权限控制保护 Agent Platform Workbench 实例时，系统会在每次用户向实例进行身份验证时评估其访问权限。例如，系统除了会在用户首次访问 JupyterLab 时评估其访问权限，之后他们每次访问时，如果其网络浏览器的 Cookie 过期，也会评估他们的访问权限。
- 使用并非从 Google 提供的基础容器 (`gcr.io/deeplearning-platform-release/workbench-container:latest`）派生而来的自定义容器会增加与我们的服务不兼容的风险，因此不支持该做法。请改为修改基础容器，以创建满足您需求的自定义容器，然后[使用自定义容器创建实例](instances/create-custom-container.md)。
- Agent Platform Workbench 实例需要来自 `cloud-notebooks-managed` 项目的映像。 Google Cloud 控制台的创建页面中提供了映像名称列表。虽然可以将自定义虚拟机 (VM) 映像或 [Deep Learning VM](https://docs.cloud.google.com/deep-learning-vm/docs/introduction?hl=zh-cn) 映像与 Agent Platform Workbench 实例搭配使用，但 Agent Platform Workbench 不会对使用这些映像时出现的意外行为或故障提供任何支持服务。
- 您无法使用 Google Cloud 控制台或 Compute Engine API 修改 Agent Platform Workbench 实例的底层虚拟机。如需修改 Agent Platform Workbench 实例的底层虚拟机，请使用 Notebooks API 中的 [`projects.locations.instances.patch`](reference/rest/v2/projects.locations.instances/patch.md) 方法或 Agent Platform SDK 中的 [`gcloud workbench instances update`](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/update?hl=zh-cn) 命令。
- 在使用 VPC Service Controls 的实例中，不支持使用[执行程序](instances/schedule-notebook-run-quickstart.md)。
- 如需将加速器与 Agent Platform Workbench 实例搭配使用，所需的加速器类型必须在实例的可用区中可用。如需了解各可用区的加速器可用性，请参阅 [GPU 区域和可用区可用性](https://docs.cloud.google.com/compute/docs/gpus/gpu-regions-zones?hl=zh-cn)。

## 后续步骤

- [创建 Agent Platform Workbench 实例](instances/create.md)。
- [比较 Gemini Enterprise Agent Platform 的笔记本解决方案](notebook-solution.md)。
