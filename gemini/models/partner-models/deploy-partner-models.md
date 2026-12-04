---
title: "从 Model Garden 部署合作伙伴模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/deploy-partner-models?hl=zh-cn
---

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

借助 Model Garden，您可以自行部署精选的合作伙伴模型（预览版）。自行部署的模型不是无服务器模型。您必须先将其部署在 Gemini Enterprise Agent Platform 上，然后才能使用。这些模型会安全地部署在您的Google Cloud 项目和 VPC 网络中。如需详细了解自行部署的模型，请参阅[“自行部署的模型”文档](../model-garden/self-deployed-models.md)。

## 购买可自行部署的合作伙伴模型

如需在 Gemini Enterprise Agent Platform 上部署可自行部署的合作伙伴模型，您必须先通过 Google Cloud Marketplace 购买它们。如需购买可自行部署的合作伙伴模型，请执行以下操作：

1. 前往 Model Garden。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden?hl=zh-cn)
2. 在**模型集合**中，点击**可自行部署的合作伙伴模型**以过滤模型列表。
3. 点击要购买的合作伙伴模型的模型卡片。
4. 点击**与销售人员联系**。
5. 填写表单并提交申请。

完成上述步骤后，您将与 Google Cloud 销售代表取得联系以完成购买。

## 部署模型

购买可自行部署的合作伙伴模型后，您可以使用**一键式部署**将其部署到 Gemini Enterprise Agent Platform 端点。此过程通过预先配置必要的设置来简化部署。

您可以使用 Google Cloud 控制台或 Python 版 Agent Platform SDK 执行一键式部署。

### 控制台

如需在 Google Cloud 控制台中部署合作伙伴模型，请执行以下操作：

1. 前往 Model Garden。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden?hl=zh-cn)
2. 找到并点击要使用的合作伙伴模型的模型卡片。
3. 点击**部署模型**。
4. 按照提示配置您的部署设置。
5. 点击**部署**。

### Python

以下示例展示了如何使用 Agent Platform SDK for Python 部署合作伙伴模型。请将占位值替换为您的具体信息。

```python
import agentplatform
from agentplatform import types

client = agentplatform.Client(project="PROJECT_ID", location="LOCATION")

response = client.model_garden.deploy_publisher_model(
  # Replace with the actual partner model ID from Model Garden
  model="PARTNER_MODEL_ID",
  config=types.DeployPublisherModelConfig(
    accept_eula=True,
    machine_type="MACHINE_TYPE",  # e.g., "a3-ultragpu-8g"
    accelerator_type="ACCELERATOR_TYPE",  # e.g., "NVIDIA_H200_141GB"
    accelerator_count=ACCELERATOR_COUNT,  # e.g., 8
    endpoint_display_name="ENDPOINT_DISPLAY_NAME",
    model_display_name="MODEL_DISPLAY_NAME",
  ),
)
print(f"Model deployed to endpoint: {response.endpoint}")
```

使用模型的经过验证的部署选项中的机器类型和加速器。如需列出这些内容，请调用 `client.model_garden.list_publisher_model_deploy_options(model="PARTNER_MODEL_ID")`。
合作伙伴模型使用其发布者的服务容器，因此您无法替换容器映像。

## 后续步骤

- [选择开放模型部署选项](../open-models/choose-serving-option.md)
- [使用以模型即服务 (MaaS) 形式提供的开放模型](../open-models/use-maas.md)
- [使用预构建容器部署开放模型](../open-models/use-prebuilt-containers.md)
- [使用自定义 vLLM 容器部署开放模型](../open-models/deploy-custom-vllm.md)
