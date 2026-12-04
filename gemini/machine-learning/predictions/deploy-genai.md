---
title: "部署生成式 AI 模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-genai?hl=zh-cn
---

本页面介绍如何将生成式 AI 模型部署到端点以进行在线推理。

## 查看 Model Garden

如果模型位于 Model Garden 中，您可以通过点击**部署**（适用于某些模型）或**打开笔记本**进行部署。

[前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden?hl=zh-cn)

否则，您可以执行以下任一操作：

- 如果您的模型与 Model Garden 中的模型类似，则您可以直接重复使用其中一个 [Model Garden 容器](https://us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers)。
- 在将[模型导入](../model-registry/import-model.md) [Gemini Enterprise Agent Platform Model Registry](../model-registry/introduction.md) 之前，请构建您自己的且符合[自定义容器推理要求](custom-container-requirements.md)的自定义容器。导入后，它将成为可以[部署到端点](../general/deployment.md)的 [`model`](../../reference/rest/v1/projects.locations.models.md) 资源。

  您可以使用我们用于构建 Model Garden 容器的 [Dockerfile 和脚本](https://github.com/GoogleCloudPlatform/vertex-ai-samples/tree/main/community-content/vertex_model_garden)作为参考或起点来构建您自己的自定义容器。

## 使用 NVIDIA NIM 提供推理服务

[NVIDIA 推断微服务 (NIM)](https://developer.nvidia.com/blog/nvidia-nim-offers-optimized-inference-microservices-for-deploying-ai-models-at-scale/) 是预训练和优化的 AI 模型，已打包为微服务。它们旨在简化高性能、可用于生产环境的 AI 应用的部署。

NVIDIA NIM 可与 [Artifact Registry](https://docs.cloud.google.com/artifact-registry/docs/overview?hl=zh-cn) 和 Gemini Enterprise Agent Platform 搭配使用，以部署用于在线推理的生成式 AI 模型。

> 如需查看使用 NVIDIA NIM 的示例，请在以下任一环境中运行“Google Cloud 上的 NVIDIA NIM ”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/generative_ai/nvidia_nim_vertexai.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fgenerative_ai%2Fnvidia_nim_vertexai.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fgenerative_ai%2Fnvidia_nim_vertexai.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/generative_ai/nvidia_nim_vertexai.ipynb)

## 自定义容器的设置

本部分介绍在导入生成式 AI 模型时，您可能需要指定的模型的 [`containerSpec`](../../reference/rest/v1/ModelContainerSpec.md) 中的字段。

您可以使用 Agent Platform REST API 或 [`gcloud ai models upload` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/upload?hl=zh-cn)指定这些字段。如需了解详情，请参阅[与容器相关的 API 字段](use-custom-container.md#fields)。

`sharedMemorySizeMb`

一些生成式 AI 模型需要更多**共享内存**。共享内存是一种进程间通信 (IPC) 机制，允许多个进程访问和操作一个通用内存块。默认共享内存大小为 64 MB。

某些模型服务器（例如 [vLLM](https://github.com/GoogleCloudPlatform/vertex-ai-samples/tree/main/community-content/vertex_model_garden/model_oss/vllm) 或 Nvidia Triton）在模型推断期间使用共享内存来缓存内部数据。如果没有足够的共享内存，某些模型服务器将无法为生成模型提供推理。所需的共享内存量（如果有）是容器和模型的实现细节。如需了解相关准则，请参阅模型服务器文档。

此外，由于共享内存可用于跨 GPU 通信，因此如果模型容器需要跨 GPU 通信，则使用更多共享内存可以提高没有 NVLink 功能（例如 L4）的加速器的性能。

如需了解如何为共享内存指定自定义值，请参阅[与容器相关的 API 字段](use-custom-container.md#fields)。

`startupProbe`

**启动探测**是一项可选探测，用于检测容器何时启动。此探测用于将运行状况探测和[活跃性检查](custom-container-requirements.md#liveness_checks)延迟到容器启动之后，这有助于防止慢启动容器过早关停。

如需了解详情，请参阅[健康检查](custom-container-requirements.md#health)。

`healthProbe`

**健康探测**检查容器是否已准备好接受流量。如果未提供健康探测，Agent Platform 将使用默认健康检查，该检查向容器的端口发出 HTTP 请求，并从模型服务器查找 `200 OK` 响应。

如果您的模型服务器在模型完全加载之前响应 `200 OK`（这是可能的，尤其是对于大型模型），则健康检查将过早成功，Gemini Enterprise Agent Platform 会在容器准备就绪之前将流量路由到容器。

在这些情况下，请指定仅在模型完全加载并准备好接受流量后才成功的自定义健康探测。

如需了解详情，请参阅[健康检查](custom-container-requirements.md#health)。

## 限制

在部署生成式 AI 模型时，请考虑以下限制：

- 生成式 AI 模型只能部署到单台机器。尚不支持多主机部署。
- 对于超出最大支持 vRAM 的超大模型（例如 [Llama 3.1 405B](../../models/open-models/use-llama.md#llama_31)），我们建议对其进行量化以适应。
