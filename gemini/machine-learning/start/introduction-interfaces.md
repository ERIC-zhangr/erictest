---
title: "Gemini Enterprise Agent Platform 的接口"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/introduction-interfaces?hl=zh-cn
---

本页面介绍可用于与 Gemini Enterprise Agent Platform 进行交互的界面以及何时应使用这些界面。您可以将这些界面与 Agent Platform 的[笔记本解决方案](../../notebooks/workbench/notebook-solution.md)之一结合使用。

某些 Gemini Enterprise Agent Platform 操作只能通过特定界面执行，因此您可能需要在工作流期间在界面之间进行切换。例如，在 Gemini Enterprise Agent Platform 上的实验中，您必须使用 API 将数据记录到实验运行中，但您可以在控制台中查看结果。

### 控制台

Google Cloud 控制台是一个图形界面，可用于处理机器学习资源。

在 Google Cloud 控制台中，您可以管理托管式数据集、模型、端点和作业。您还可以通过控制台访问其他 Google Cloud 服务，例如 Cloud Storage 和 BigQuery。

如果您希望通过图形界面查看和管理 Gemini Enterprise Agent Platform 资源和可视化，请使用 Google Cloud 控制台。

如需了解详情，请参阅 Gemini Enterprise Agent Platform 部分的**信息中心**页面：

[转至控制台](https://console.cloud.google.com/agent-platform/?hl=zh-cn)

### gcloud

[Google Cloud 命令行界面 (CLI)](https://docs.cloud.google.com/sdk/gcloud?hl=zh-cn) 是一套使用 `gcloud` 命令创建和管理 Google Cloud 资源的工具。

如果您要通过命令行或脚本和其他自动化功能管理 Gemini Enterprise Agent Platform 资源，请使用 Google Cloud CLI。

如需了解详情，请参阅[安装 Google Cloud CLI](https://docs.cloud.google.com/sdk/docs/install?hl=zh-cn) 和 [`gcloud ai`](https://docs.cloud.google.com/sdk/gcloud/reference/ai?hl=zh-cn) 参考文档。

### Terraform

Terraform 是一种基础设施即代码 (IaC) 工具，可用于为多项Google Cloud 服务（包括 Gemini Enterprise Agent Platform）预配基础设施，例如资源和权限。

您可以在 Terraform 配置文件中为 Google Cloud项目定义 Gemini Enterprise Agent Platform 资源和权限。您随后可以使用 Terraform，通过创建新资源和更新现有资源将配置应用于项目。

如果要在 Google Cloud 项目中标准化 Gemini Enterprise Agent Platform 资源的基础架构，并在满足资源依赖项的同时更新现有的 Google Cloud项目基础架构，请使用 Terraform。

如需开始使用，请参阅 [Terraform 对 Gemini Enterprise Agent Platform 的支持](use-terraform-vertex-ai.md)。

### Python

使用 [Agent Platform SDK for Python](../python-sdk/use-python-sdk.md) 以编程方式自动执行 Gemini Enterprise Agent Platform 工作流。

Agent Platform SDK for Python 类似于 Gemini Enterprise Agent Platform Python 客户端库，但 SDK 级别更高且更精细。如需了解详情，请参阅[了解 SDK 和客户端库的区别](../python-sdk/use-python-sdk.md#sdk-vs-client-library)。

如需开始使用，请参阅[安装 Agent Platform SDK](install-sdk.md)。

### 客户端库

客户端库使用每种受支持的语言的自然惯例来调用 Agent Platform API 并减少您必须编写的样板代码。

Gemini Enterprise Agent Platform 支持以下语言：

- Python。Gemini Enterprise Agent Platform Python 客户端库会在您安装 [Agent Platform SDK for Python](../python-sdk/use-python-sdk.md) 时安装。
- Java
- Node.js
- C#
- Go

如需了解详情，请参阅[安装 Gemini Enterprise Agent Platform 客户端库](client-libraries.md)。

### REST

Gemini Enterprise Agent Platform REST API 提供 RESTful 服务，用于管理作业、模型和端点，以及使用 Google Cloud上的托管模型进行预测。

如果您需要使用自己的库从应用调用 Agent Platform API，请使用 REST API。

如需开始使用，请参阅 [Agent Platform API REST 参考文档](../../reference/rest.md)。

## 后续步骤

- [设置项目和开发环境](cloud-environment.md)。
- [选择训练方法](training-methods.md)。
- [图片](../tutorials/image-classification-automl/overview.md)、[表格](../tutorials/tabular-automl/overview.md)和[自定义训练](../tutorials/image-classification-custom/overview.md)的教程。
- 了解[在 Gemini Enterprise Agent Platform 上实现自定义训练的机器学习模型的最佳实践](https://docs.cloud.google.com/architecture/ml-on-gcp-best-practices?hl=zh-cn)。
