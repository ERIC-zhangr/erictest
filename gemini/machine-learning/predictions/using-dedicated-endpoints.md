---
title: "使用专用公共端点进行在线推理"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/using-dedicated-endpoints?hl=zh-cn
---

*专用公共端点*是用于在线推理的公共端点。它具有以下优点：

- **专用网络**：当您向专用公共端点发送推理请求时，该请求会与其他用户的流量隔离开。
- **优化网络延迟时间**
- **支持更大的载荷**：最大 10 MB。
- **更长的请求超时时间**：最多可配置 1 小时。
- **支持生成式 AI**：支持流式传输和 gRPC。推理超时时间最长可配置为 1 小时。

因此，建议采用专用公共端点作为最佳实践，用于提供 Gemini Enterprise Agent Platform 在线推理。

> **注意**：经过调优的 Gemini 模型只能部署到共享公共端点。

如需了解详情，请参阅[选择端点类型](choose-endpoint-type.md)。

## 创建专用公共端点并将模型部署到该端点

您可以使用Google Cloud 控制台创建专用端点并将模型部署到该端点。如需了解详情，请参阅[使用 Google Cloud 控制台部署模型](deploy-model-console.md)。

您还可以使用 Gemini Enterprise API 创建专用公共端点并将模型部署到该端点，如下所示：

1. [创建专用公共端点](create-public-endpoint.md)。
   在创建端点时，支持配置推理超时和请求-响应日志记录设置。
2. [使用 Gemini Enterprise API 部署模型](deploy-model-api.md)。

## 从专用公共端点获取在线推理结果

专用端点同时支持 HTTP 和 gRPC 通信协议。对于 gRPC 请求，必须包含 x-vertex-ai-endpoint-id 标头，以便正确识别端点。支持以下 API：

- 预测
- RawPredict
- StreamRawPredict
- Chat Completion（仅限 Gemini Enterprise Agent Platform Model Garden）

您可以使用 Agent Platform SDK for Python 向专用公共端点发送在线推理请求。如需了解详情，请参阅[向专用公共端点发送在线推理请求](get-online-predictions.md#inference-request-dedicated)。

## 教程

> 如需了解详情，请在以下某个环境中运行“ Model Garden - Gemma（部署）”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma_deployment_on_vertex.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fcommunity%2Fmodel_garden%2Fmodel_garden_gemma_deployment_on_vertex.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fcommunity%2Fmodel_garden%2Fmodel_garden_gemma_deployment_on_vertex.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma_deployment_on_vertex.ipynb)

## 限制

- 不支持部署经过调优的 Gemini 模型。
- 不支持 VPC Service Controls。请改用 Private Service Connect 端点。

## 后续步骤

- 了解 Gemini Enterprise Agent Platform 在线推理[端点类型](choose-endpoint-type.md)。
