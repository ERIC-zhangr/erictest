---
title: "Gemini Enterprise Agent Platform Pipelines 的接口"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/interfaces?hl=zh-cn
---

> 如需了解详情，请在以下某个环境中运行“了解如何构建基于 Python 函数的 Kubeflow 流水线组件”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/lightweight_functions_component_io_kfp.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fpipelines%2Flightweight_functions_component_io_kfp.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fpipelines%2Flightweight_functions_component_io_kfp.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/lightweight_functions_component_io_kfp.ipynb)

本页列出了可用于在 Agent Platform Pipelines 上定义和运行机器学习流水线的接口。

## 用于定义流水线的接口

Agent Platform Pipelines 支持使用 Kubeflow Pipelines (KFP) SDK 或 TensorFlow Extended (TFX) SDK 定义的机器学习流水线。

### Kubeflow Pipelines (KFP) SDK

![Kubeflow Pipelines 徽标](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/pipelines/images/icons/kfp_logo.png?hl=zh-cn)

如果您不需要使用 TensorFlow Extended 处理大量
结构化数据或文本数据，请在所有用例中使用 KFP。Agent Platform Pipelines 支持 KFP SDK v2.0 或更高版本。

使用 KFP SDK 时，您可以通过构建自定义
组件以及重复使用预构建的组件（例如
Google Cloud 流水线组件 Google Cloud ）来定义机器学习工作流。借助流水线组件，您可以在机器学习流水线中轻松使用 AutoML 等 Gemini Enterprise
服务。Agent Platform Pipelines
支持 Google Cloud Pipeline Components SDK v2 或更高版本。如需详细了解
Google Cloud 流水线组件，请参阅
[流水线组件](components-introduction.md)简介。 Google Cloud

如需了解如何使用 Kubeflow Pipelines 构建流水线，请参阅
[构建流水线](build-pipeline.md)。如需详细了解
Kubeflow Pipelines，请参阅[Kubeflow Pipelines 文档](https://www.kubeflow.org/docs/components/pipelines/)。

### TensorFlow Extended (TFX) SDK

![TFX SDK 徽标](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/pipelines/images/icons/tfx_icon.png?hl=zh-cn)

如果您在机器学习工作流中使用 TensorFlow Extended 处理
TB 级结构化数据或文本数据，请使用 TFX。Agent Platform Pipelines 支持 TFX SDK v0.30.0 或更高版本。

如需了解如何使用 TFX 构建机器学习流水线，请参阅
[入门生产环境](https://www.tensorflow.org/tfx/tutorials?hl=zh-cn)
中的 [正式版教程](https://www.tensorflow.org/tfx/tutorials?hl=zh-cn#tfx-on-google-cloud)。

## 用于运行流水线的接口

定义机器学习流水线后，您可以使用以下任一接口创建机器学习流水线运行：

- REST API
- SDK 客户端
- Google Cloud 控制台

> **注意** ：Agent Platform Pipelines 不支持 gcloud CLI 界面。

如需详细了解可用于与 Gemini Enterprise API 交互的接口，请参阅 [Gemini Enterprise API 的接口](../start/introduction-interfaces.md)。

### REST API

如需使用 REST 创建流水线运行，请使用 `Pipelines` 服务 API。此 API 使用 [`projects.locations.pipelineJobs`](../../reference/rest/v1/projects.locations.pipelineJobs.md) REST 资源。

> **注意**：对 `Pipelines` Service API 的重大更改会作为预览版发布进行传达。您可以测试预览版中公布的更改，请参阅 [`projects.locations.pipelineJobs` (v1beta1)](../../reference/rest/v1beta1/projects.locations.pipelineJobs.md) 的 API 文档。如需详细了解预览版发布阶段，请参阅[发布阶段说明](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)。

### SDK 客户端

借助 Agent Platform Pipelines，您可以使用 Vertex AI SDK for Python 或客户端库创建流水线运行。

#### Agent Platform SDK for Python

建议使用 Vertex AI SDK for Python (`aiplatform`) 以编程方式使用 `Pipelines` 服务 API。如需详细了解此 SDK，请参阅 [API 文档，了解 `google.cloud.aiplatform.PipelineJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform/google.cloud.aiplatform.PipelineJob?hl=zh-cn)。

#### 客户端库

客户端库是以编程方式生成的 API 客户端 (GAPIC) SDK。Agent Platform Pipelines 支持以下客户端库：

- Python (`aiplatform` `v1` 和 `v1beta1`)
- Java
- Node.js
- [Go](https://cloud.google.com/go/docs/reference/cloud.google.com/go/aiplatform/latest/apiv1?hl=zh-cn#cloud_google_com_go_aiplatform_apiv1_PipelineClient)

如需了解详情，请参阅[安装 Gemini Enterprise Agent Platform 客户端库](../start/client-libraries.md)。

### Google Cloud 控制台（GUI）

建议使用Google Cloud 控制台来检查和监控流水线运行。您还可以使用 Google Cloud 控制台执行其他任务，例如创建、删除和克隆流水线运行、访问模板库以及检索流水线运行的结算标签。

[前往控制台中的“流水线” Google Cloud](https://console.cloud.google.com/agent-platform/pipelines?hl=zh-cn)

## 后续步骤

- 首先，[了解如何使用 Kubeflow Pipelines SDK 定义流水线](build-pipeline.md)。
- [了解如何运行流水线](run-pipeline.md)。
- 了解在 Gemini Enterprise Agent Platform 上实现自定义训练的机器学习模型的[最佳实践](https://cloud.google.com/architecture/ml-on-gcp-best-practices?hl=zh-cn#machine-learning-workflow-orchestration)。
