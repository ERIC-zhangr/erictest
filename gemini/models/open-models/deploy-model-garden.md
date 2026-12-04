---
title: "从 Model Garden 部署开放模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-model-garden?hl=zh-cn
---

借助 Model Garden，您可以自行部署开放模型。自行部署的模型不是无服务器模型。您必须先将其部署在 Gemini Enterprise Agent Platform 上，然后才能使用。这些模型会安全地部署在您的 Google Cloud 项目和 VPC 网络中。如需详细了解自行部署的模型，请参阅[“自行部署的模型”文档](../model-garden/self-deployed-models.md)。

如需了解如何部署合作伙伴模型，请参阅[从 Model Garden 部署合作伙伴模型](../partner-models/deploy-partner-models.md)。

## 可自行部署的开放模型

Model Garden 中的开放模型可能同时以托管式 API (MaaS) 和可自行部署的模型两种形式提供。如果给定模型同时提供这两种服务，则托管式 API 的模型卡片名称中将包含 **API 服务**字样，而可自行部署的模型则不会包含。

### 列出模型

如需获取可自行部署的开放模型列表，请执行以下操作：

1. 前往 Model Garden。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden?hl=zh-cn)
2. 在**功能**过滤条件中，选择**开放模型**和**一键部署**。

## 部署模型

确定要部署的开放模型后，您可以使用*一键式部署*功能将该模型部署到 Gemini Enterprise Agent Platform 端点。您可以使用 Google Cloud 控制台或 Agent Platform SDK for Python 执行一键部署。

### 控制台

如需在 Google Cloud 控制台中部署模型，请执行以下操作：

1. 前往 Model Garden。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden?hl=zh-cn)
2. 找到并点击要使用的模型的模型卡片。
3. 点击**部署模型**。
4. 根据提供的说明配置您的部署。
5. 点击**部署**。

### Python

以下示例展示了如何使用 Agent Platform SDK for Python 部署模型。

```python
import agentplatform
from agentplatform import types

client = agentplatform.Client(project="PROJECT_ID", location="us-central1")

response = client.model_garden.deploy_publisher_model(
  model="meta/llama3-3@llama-3.3-70b-instruct",
  config=types.DeployPublisherModelConfig(
    accept_eula=True,
    machine_type="g4-standard-96",
    accelerator_type="NVIDIA_RTX_PRO_6000",
    accelerator_count=2,
    serving_container_image_uri="us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20251205_0916_RC01",
    endpoint_display_name="llama-3-3-70b-instruct-mg-one-click-deploy",
    model_display_name="llama-3-3-70b-instruct",
  ),
)
print(f"Model deployed to endpoint: {response.endpoint}")
```

机器类型、加速器和容器映像必须来自同一经过验证的部署选项。如需列出模型的选项，请调用 `client.model_garden.list_publisher_model_deploy_options(model="MODEL_ID")`。

默认情况下，模型通过专用端点提供。如需改为通过共享区域级 DNS 提供服务，请设置 `dedicated_endpoint_disabled=True`。

### 部署具有自定义权重的模型

> **预览**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

借助 Model Garden，您可以从 Cloud Storage 存储桶部署具有自定义权重的[受支持模型](../model-garden/deploy-models-with-custom-weights.md#supported_models)。如需详细了解如何部署具有自定义权重的模型，请参阅[部署具有自定义权重的模型](../model-garden/deploy-models-with-custom-weights.md)。
您可以使用 Google Cloud 控制台、Google Cloud CLI、Agent Platform API 或 Agent Platform SDK for Python 部署自定义权重。

> 如需查看从 Model Garden 部署具有自定义权重的开放模型的示例，请在您选择的环境中运行以下笔记本：
>
>
>
> - "Gemini Enterprise Agent Platform Model Garden - Deployment Tutorial":
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_deployment_tutorial.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fcommunity%2Fmodel_garden%2Fmodel_garden_deployment_tutorial.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fcommunity%2Fmodel_garden%2Fmodel_garden_deployment_tutorial.ipynb&hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_deployment_tutorial.ipynb)
> - “Gemini Enterprise Agent Platform Model Garden - Gemma 2（部署）”：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma2_deployment_on_vertex.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fcommunity%2Fmodel_garden%2Fmodel_garden_gemma2_deployment_on_vertex.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fcommunity%2Fmodel_garden%2Fmodel_garden_gemma2_deployment_on_vertex.ipynb&hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma2_deployment_on_vertex.ipynb)
> - “使用自定义权重在 Gemini Enterprise Agent Platform 上提供开放模型服务”：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/open-models/get_started_with_model_garden_sdk_custom_import.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fopen-models%2Fget_started_with_model_garden_sdk_custom_import.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fopen-models%2Fget_started_with_model_garden_sdk_custom_import.ipynb&hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/open-models/get_started_with_model_garden_sdk_custom_import.ipynb)

## 后续步骤

- [选择开放模型部署选项](choose-serving-option.md)
- [使用以模型即服务 (MaaS) 形式提供的开放模型](use-maas.md)
- [使用预构建容器部署开放模型](use-prebuilt-containers.md)
- [使用自定义 vLLM 容器部署开放模型](deploy-custom-vllm.md)
