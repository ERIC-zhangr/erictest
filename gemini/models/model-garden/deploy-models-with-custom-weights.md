---
title: "部署具有自定义权重的模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/deploy-models-with-custom-weights?hl=zh-cn
---

> **预览**
>
>
>
> 部署具有自定义权重的模型是一项预览版功能，受 [Google Cloud 服务专用条款](https://cloud.google.com/terms/service-terms?hl=zh-cn)的“正式发布前产品条款”约束。我们对正式发布前产品和功能的支持可能比较有限，并且对正式发布前产品和功能的更改可能与其他正式发布前版本不兼容。如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)。
>  此外，使用 Gemini Enterprise Agent Platform 上的 Gemini API 即表示您同意生成式 AI 预览版[条款及条件](https://cloud.google.com/trustedtester/aitos?hl=zh-cn)（“预览版条款”）。

> 如需查看有关如何部署具有自定义权重的模型的示例，请在以下环境之一中运行“使用 Agent Platform Model Garden SDK 在 Agent Platform 上导入、部署和提供自定义开放模型”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/open-models/get_started_with_model_garden_sdk_custom_import.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fopen-models%2Fget_started_with_model_garden_sdk_custom_import.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fopen-models%2Fget_started_with_model_garden_sdk_custom_import.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/open-models/get_started_with_model_garden_sdk_custom_import.ipynb)

部署具有自定义权重的模型是一项预览版服务。您可以基于一组预定义的基础模型对模型进行微调，并在 Gemini Enterprise Agent Platform Model Garden 上部署您的自定义模型。您可以将模型制品上传到项目中的 Cloud Storage 存储桶，从而部署使用自定义权重导入的自定义模型，这在 Agent Platform 中只需点击一下即可完成。

VPC Service Controls 支持自定义权重。

### 支持的模型

以下基础模型支持部署具有自定义权重的模型的公开预览版：

| **模型名称** | **版本** |
| --- | --- |
| Llama | - Llama-2：7B、13B - Llama-3.1：8B、70B - Llama-3.2：1B、3B - Llama-4：Scout-17B、Maverick-17B - CodeLlama-13B |
| Gemma | - Gemma-2：9B、27B - Gemma-3：1B、4B、3-12B、27B - Gemma-4：26B-A4B-it、31B-it、E2B-it、E4B-it - Medgemma：4B、27B-text |
| Qwen | - Qwen2：1.5B - Qwen2.5：0.5B、1.5B、7B、32B - Qwen3：0.6B、1.7B、4B、8B、32B、Qwen3-Coder-480B-A35B-Instruct、Qwen3-Next-80B-A3B-Instruct、Qwen3-Next-80B-A3B-Thinking、Qwen3-VL-8B-Instruct - Qwen3.5：9B - Qwen3.6：27B、35B A3B |
| Deepseek | - Deepseek-R1 - Deepseek-V3 - DeepSeek-V3.1 |
| Mistral 和 Mixtral | - Mistral-7B-v0.1 - Mixtral-8x7B-v0.1 - Mistral-Nemo-Base-2407 |
| Phi-4 | - Phi-4-reasoning |
| OpenAI OSS | - gpt-oss：20B、120B |

### 限制

自定义权重不支持导入[量化模型](https://ai.google.dev/edge/litert/models/post_training_quantization?hl=zh-cn)。

### 模型文件

您必须以 Hugging Face 权重格式提供模型文件。如需详细了解 Hugging Face 权重格式，请参阅[使用 Hugging Face 模型](../open-models/use-hugging-face-models.md)。

如果未提供所需文件，模型部署可能会失败。

下表列出了模型文件类型，这些类型取决于模型的架构：

| **模型文件内容** | **文件类型** |
| --- | --- |
| 模型配置 | - `config.json` |
| 模型权重 | - `*.safetensors` - `*.bin` |
| 权重指数 | - `*.index.json` |
| 词元化器文件 | - `tokenizer.model` - `tokenizer.json` - `tokenizer_config.json` |

### 位置

您可以通过 Model Garden 服务在所有区域中部署自定义模型。

### 前提条件

本部分演示了如何部署自定义模型。

#### 准备工作

1. 在 Google Cloud 控制台中，激活 Cloud Shell。

   [激活 Cloud Shell](https://console.cloud.google.com/?cloudshell=true&hl=zh-cn)

   [Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works?hl=zh-cn) 会话随即会在 Google Cloud 控制台的底部启动，并显示命令行提示符。Cloud Shell 是一个已安装 Google Cloud CLI 且已为当前项目设置值的 Shell 环境。该会话可能需要几秒钟时间来完成初始化。

本教程假定您使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn) 与 Google Cloud进行互动。如果您想使用其他 shell 取代 Cloud Shell，请执行以下额外的配置：

1. [安装](https://docs.cloud.google.com/sdk/docs/install?hl=zh-cn) Google Cloud CLI。
2. 如果您使用的是外部身份提供方 (IdP)，则必须先[使用联合身份登录 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud?hl=zh-cn)。
3. 如需[初始化](https://docs.cloud.google.com/sdk/docs/initializing?hl=zh-cn) gcloud CLI，请运行以下命令：

   ```bash
   gcloud init
   ```

### 部署自定义模型

本部分演示了如何部署自定义模型。

如果您使用的是命令行界面 (CLI)、Python 或 JavaScript，请将以下变量替换为相应的值，以便代码示例正常运行：

- **`REGION`**：您的区域。例如 `us-central1`。
- **`MODEL_GCS`**：您的 Google Cloud 模型。例如 `gs://my-bucket/meta-llama/Llama-3.2-1B-Instruct`。
- **`PROJECT_ID`**：您的项目 ID。
- **`MODEL_ID`**：您的模型 ID。
- **`MACHINE_TYPE`**：您的机器类型。例如 `g2-standard-12`。
- **`ACCELERATOR_TYPE`**：您的加速器类型。例如 `NVIDIA_L4`。
- **`ACCELERATOR_COUNT`**：您的加速器数量。
- **`PROMPT`**：您的文本提示。

### 控制台

以下步骤介绍了如何使用 Google Cloud 控制台部署具有自定义权重的模型。

1. 在 Google Cloud 控制台中，前往 **Model Garden** 页面。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden?hl=zh-cn)
2. 点击**部署具有自定义权重的模型**。系统随即会显示**部署具有自定义权重的模型**窗格。
3. 在**模型来源**部分中，执行以下操作：

  1. 点击**浏览**，然后选择存储模型的存储桶，再点击**选择**。
  2. 可选：在**模型名称**字段中输入模型名称。

4. 在**部署设置**部分，执行以下操作：

  1. 在**区域**字段中，选择您的区域，然后点击**确定**。
  2. 在**机器规格**字段中，选择用于部署模型的机器规格。
  3. 可选：在**端点名称**字段中，默认会显示模型的端点。但是，您可以在相应字段中输入其他端点名称。
  4. 如果您的项目强制执行 VPC-SC，或者您更喜欢专用访问，请从**端点访问**字段中选择**专用 (Private Service Connect)**。否则，请选择**公开**。
  5. 如果您使用 Private Service Connect，请在**项目 ID** 字段中输入项目 ID，这些项目是查询客户端运行的项目，或者点击**选择项目 ID** 以显示包含项目 ID 的对话框。

     如果您点击**选择项目 ID**，请执行以下操作：

    1. 找到包含尝试访问模型的代码的项目。
    2. 点击项目对应的复选框。
    3. 点击**选择**。

5. 点击**部署**。

### gcloud CLI

此命令演示了如何将模型部署到特定区域。

```bash
gcloud ai model-garden models deploy --model=${MODEL_GCS} --region ${REGION}
```

此命令演示了如何将模型部署到特定区域，并指定其机器类型、加速器类型和加速器数量。如果您想选择特定的机器配置，则必须设置所有这三个字段。

```bash
gcloud ai model-garden models deploy --model=${MODEL_GCS} --machine-type=${MACHINE_TYE} --accelerator-type=${ACCELERATOR_TYPE} --accelerator-count=${ACCELERATOR_COUNT} --region ${REGION}
```

### Python

这些示例需要 `google-cloud-agentplatform` 2.7.0 或更高版本，以及适用于 `client.endpoints` 的 `pandas`：`pip install "google-cloud-agentplatform>=2.7.0" pandas`。

该调用会等待模型开始提供服务，并返回端点和已部署模型的资源名称。如果您设置了机器类型，则还必须设置加速器类型和加速器数量。

```python
import agentplatform
from agentplatform import types

client = agentplatform.Client(
  project="PROJECT_ID",
  location="REGION",
)

response = client.model_garden.deploy_custom_model(
  src="MODEL_GCS",
  config=types.DeployCustomModelConfig(
    machine_type="MACHINE_TYPE",
    accelerator_type="ACCELERATOR_TYPE",
    accelerator_count=ACCELERATOR_COUNT,
    model_display_name="custom-model",
    endpoint_display_name="custom-model-endpoint",
  ),
)

prediction = client.endpoints.predict(
  name=response.endpoint,
  instances=[{"prompt": "PROMPT"}],
)
print(prediction.predictions)
```

或者，您也可以不向 `deploy_custom_model()` 方法传递配置。

```python
import agentplatform

client = agentplatform.Client(
  project="PROJECT_ID",
  location="REGION",
)

response = client.model_garden.deploy_custom_model(
  src="MODEL_GCS",
)

prediction = client.endpoints.predict(
  name=response.endpoint,
  instances=[{"prompt": "PROMPT"}],
)
print(prediction.predictions)
```

### curl

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://${REGION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${REGION}:deploy" \
  -d '{
    "custom_model": {
    "gcs_uri": "'"${MODEL_GCS}"'"
  },
  "destination": "projects/'"${PROJECT_ID}"'/locations/'"${REGION}"'",
  "model_config": {
     "model_user_id": "'"${MODEL_ID}"'",
  },
}'
```

或者，您也可以使用 API 显式设置机器类型。

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://${REGION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${REGION}:deploy" \
  -d '{
    "custom_model": {
    "gcs_uri": "'"${MODEL_GCS}"'"
  },
  "destination": "projects/'"${PROJECT_ID}"'/locations/'"${REGION}"'",
  "model_config": {
     "model_user_id": "'"${MODEL_ID}"'",
  },
  "deploy_config": {
    "dedicated_resources": {
      "machine_spec": {
        "machine_type": "'"${MACHINE_TYPE}"'",
        "accelerator_type": "'"${ACCELERATOR_TYPE}"'",
        "accelerator_count": '"${ACCELERATOR_COUNT}"'
      },
      "min_replica_count": 1
    }
  }
}'
```

## 使用 API 进行部署

VPC Service Controls 仅适用于专用私有端点。因此，您必须在以下代码示例中设置 `private_service_connect_config`，该示例演示了如何使用 API 进行部署：

### curl

```bash session
  curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
    "https://us-central1-aiplatform.googleapis.com/v1beta1/projects/YOUR_PROJECT/locations/us-central1:deploy" \
    -d '{
      "custom_model": {
        "model_id": "test-mg-deploy-092301",
        "gcs_uri": "gs://YOUR_GCS_BUCKET"
      },
      "destination": "projects/YOUR_PROJECT/locations/us-central1",
      "endpoint_config": {
        "endpoint_display_name": "psc-ep1",
        "private_service_connect_config": {
          "enablePrivateServiceConnect": true,
          "projectAllowlist": ["YOUR_PROJECT"]
        }
      },
      "deploy_config": {
        "dedicated_resources": {
          "machine_spec": {
            "machine_type": "g2-standard-24",
            "accelerator_type": "NVIDIA_L4",
            "accelerator_count": 2
          },
          "min_replica_count": 1,
          "max_replica_count": 1
        }
      }
    }'
```

## 使用 Google Cloud 控制台获取端点 ID 和模型 ID

部署完成后，请按照以下步骤操作：

1. 在 Google Cloud 控制台中，前往 **Model Garden** 页面。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden?hl=zh-cn)
2. 点击**查看我的端点和模型**。
3. 在**我的端点**表格中，查看您刚刚从**名称**列部署的端点。系统会显示**详情**页面。
4. 点击**已部署的模型**表格中的模型。
5. 选择**版本详情**页面。模型 ID 会显示在表格的**环境变量**行中。

## 设置 Private Service Connect

您正在添加新端点以访问 Google API。此端点可在您选择的 VPC 网络的所有区域中使用。此外，请考虑以下事项：

- 对于使用混合连接来连接到端点 VPC 网络的网络，其中的客户端可以访问该端点。如需了解详情，请参阅[通过端点访问Google API](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-apis?hl=zh-cn)。
- 对等互连的 VPC 网络中的客户端无法访问端点。

### 列出端点以获取服务连接

此代码示例演示了如何列出端点以获取服务连接。

### curl

```bash session
$ curl \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://us-central1-aiplatform.googleapis.com/v1beta1/projects/YOUR_PROJECT/locations/us-central1/endpoints/YOUR_ENDPOINT_ID"
```

这是列表端点响应。

```bash session
  {
  "name": "projects/440968033208/locations/us-central1/endpoints/mg-endpoint-2c6ae2be-1491-43fe-b179-cb5a63e2c955",
  "displayName": "psc-ep1",
  "deployedModels": [
    {
      "id": "4026753529031950336",
      "model": "projects/440968033208/locations/us-central1/models/mg-custom-1758645924",
      "displayName": "null-null-null-1758645933",
      "createTime": "2025-09-23T16:45:45.169195Z",
      "dedicatedResources": {
        "machineSpec": {
          "machineType": "g2-standard-24",
          "acceleratorType": "NVIDIA_L4",
          "acceleratorCount": 2
        },
        "minReplicaCount": 1,
        "maxReplicaCount": 1
      },
      "enableContainerLogging": true,
      "privateEndpoints": {
        "serviceAttachment": "projects/qdb392d34e2a11149p-tp/regions/us-central1/serviceAttachments/gkedpm-fbbc4061323c91c14ab4d961a2f8b0"
      },
      "modelVersionId": "1",
      "status": {
        "lastUpdateTime": "2025-09-23T17:26:10.031652Z",
        "availableReplicaCount": 1
      }
    }
  ],
  "trafficSplit": {
    "4026753529031950336": 100
  },
  "etag": "AMEw9yPIWQYdbpHu6g6Mhpu1_10J062_oR9Jw9txrp8dFFbel7odLgSK8CGIogAUkR_r",
  "createTime": "2025-09-23T16:45:45.169195Z",
  "updateTime": "2025-09-23T17:13:36.320873Z",
  "privateServiceConnectConfig": {
    "enablePrivateServiceConnect": true,
    "projectAllowlist": [
      "ucaip-vpc-s-1605069239-dut-24"
    ]
  }
}
```

### 创建 Private Service Connect

如需创建 Private Service Connect (PSC)，请按以下步骤操作：

1. 在 Google Cloud 控制台中，前往 **Private Service Connect** 页面。系统会显示**已连接的端点**页面。

   [前往 Private Service Connect](https://console.cloud.google.com/net-services/psc/list/consumers?hl=zh-cn)
2. 点击 **+ 连接端点**。系统会显示**连接端点**页面。
3. 从**目标**字段中选择一个选项。您可以选择 **Google API**（提供对大多数 Google API 和服务的访问权限）或**已发布服务**（提供对已发布服务的访问权限）。
4. 在**目标详情**部分中，从**范围**列表中选择一个值，然后从**软件包类型**列表中选择一个值。
5. 在**端点详情**部分中，执行以下操作：

  1. 在**端点名称**字段中输入名称。
  2. 从**网络**列表中选择一个值。选择位于您项目中的 VPC 网络。如果您必须在服务项目中创建一个在宿主项目内使用共享 VPC 网络的 PSC 端点，请使用 Google Cloud CLI 或发送 API 请求。
  3. 从 **IP 地址**列表中选择一个值。

6. 展开 **Service Directory** 部分。
7. 从**区域**列表中选择一个区域。
8. 从**命名空间**列表中选择一个命名空间。
9. 点击**添加端点**。 **端点**表会更新，其中包含新端点对应的行。

## 进行查询

本部分介绍了如何创建公共端点和专用端点。

### 向公共端点发出查询

模型部署后，自定义权重支持公共专用端点。您可以使用 API 或 SDK 发送查询。

在发送查询之前，您必须获取端点网址、端点 ID 和模型 ID，这些信息可在 Google Cloud 控制台中找到。

请按照以下步骤获取相关信息：

1. 在 Google Cloud 控制台中，前往 **Model Garden** 页面。

   [Model Garden](https://console.cloud.google.com/agent-platform/model-garden?hl=zh-cn)
2. 点击**查看我的端点和模型**。
3. 从**区域**列表中选择您的区域。
4. 如需获取端点 ID 和端点网址，请在**我的端点**部分中点击您的端点。

   您的端点 ID 会显示在**端点 ID** 字段中。

   您的公共端点网址会显示在**专用端点**字段中。
5. 如需获取模型 ID，请在**已部署的模型**部分中找到您的模型，然后按照以下步骤操作：

  1. 点击**模型**字段中已部署模型的名称。
  2. 点击**版本详细信息**。您的模型 ID 会显示在**模型 ID** 字段中。

获取端点和已部署模型信息后，请参阅以下代码示例，了解如何发送推理请求，或参阅[向专用公共端点发送在线推理请求](../../machine-learning/predictions/get-online-predictions.md#inference-request-dedicated)。

### API

以下代码示例演示了根据您的应用场景使用该 API 的不同方式。

**对话补全（一元）**

此示例请求会向模型发送完整的对话消息，并在生成整个回答后以单个块的形式获取回答。这类似于发送短信并获得一条完整的回复。

```bash session
  curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
    "https://${ENDPOINT_URL}/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/endpoints/${ENDPOINT_ID}/chat/completions" \
    -d '{
    "model": "'"${MODEL_ID}"'",
    "temperature": 0,
    "top_p": 1,
    "max_tokens": 154,
    "ignore_eos": true,
    "messages": [
      {
        "role": "user",
        "content": "How to tell the time by looking at the sky?"
      }
    ]
  }'
```

**对话补全（流式传输）**

此请求是一元对话补全请求的流式传输版本。通过向请求添加 `"stream": true`，模型会在生成回答的过程中分段发送回答。这对于在聊天应用中创建实时打字机效果非常有用。

```bash session
  curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \  "https://${ENDPOINT_URL}/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/endpoints/${ENDPOINT_ID}/chat/completions" \
    -d '{
    "model": "'"${MODEL_ID}"'",
    "stream": true,
    "temperature": 0,
    "top_p": 1,
    "max_tokens": 154,
    "ignore_eos": true,
    "messages": [
      {
        "role": "user",
        "content": "How to tell the time by looking at the sky?"
      }
    ]
  }'
```

**预测**

此请求会直接发送提示，以从模型获取推理。这通常用于不一定需要对话的任务，例如文本摘要或分类。

```bash session
  curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
  "https://${ENDPOINT_URL}/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/endpoints/${ENDPOINT_ID}:predict" \
    -d '{
    "instances": [
      {
        "prompt": "How to tell the time by looking at the sky?",
        "temperature": 0,
        "top_p": 1,
        "max_tokens": 154,
        "ignore_eos": true
      }
    ]
  }'
```

**原始预测**

此请求是预测请求的流式传输版本。通过使用 `:streamRawPredict` 端点并包含 `"stream": true`，此请求会发送直接提示，并接收模型在生成时作为连续数据流的输出，这与流式传输聊天完成请求类似。

```bash session
  curl -X POST \
    -N \
    --output - \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
    "https://${ENDPOINT_URL}/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/endpoints/${ENDPOINT_ID}:streamRawPredict" \
    -d '{
    "instances": [
      {
        "prompt": "How to tell the time by looking at the sky?",
        "temperature": 0,
        "top_p": 1,
        "max_tokens": 154,
        "ignore_eos": true,
        "stream": true
      }
    ]
  }'
```

### SDK

此代码示例使用 SDK 向模型发送查询，并从该模型获取回答。

```python
import agentplatform

client = agentplatform.Client(
  project="PROJECT_ID",
  location="LOCATION",
)

# Requests to a dedicated endpoint are sent to its dedicated DNS automatically.
response = client.endpoints.predict(
  name="projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID",
  instances=[{"prompt": "How to tell the time by looking at the sky?"}],
)
print(response.predictions)
```

### 查询专用端点

您可以使用允许的项目中的笔记本或虚拟机来测试查询。

此示例查询可让您将变量替换为您的 IP、项目、端点 ID 和模型 ID（从上述“部署”步骤中获取）

### curl

Chat 补全

```bash session
curl -X POST -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" 'https://YOUR_IP/v1beta1/projects/YOUR_PROJECT_ID/locations/YOUR_LOCATION/endpoints/YOUR_ENDPOINT_ID/chat/completions' -d '{ "model": "YOUR_MODEL_ID", "max_tokens": 300, "messages": [{ "role": "user", "content": "how to tell the time by looking at sky?" }]}'
```

预测

```bash session
curl -X POST -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" 'https://YOUR_IP/v1beta1/projects/YOUR_PROJECT_ID/locations/YOUR_LOCATION/endpoints/YOUR_ENDPOINT_ID:predict' -d '{
  "instances": [
    {
      "prompt": "Summarize Goog stock performance",
      "temperature": 0,
      "top_p": 1,
      "max_tokens": 154,
      "ignore_eos": true
    }
  ]
}'
```

## 详细了解 Gemini Enterprise Agent Platform 中的自行部署模型

- 如需详细了解 Gemini Enterprise Agent Platform 在线预测专用私有端点，请参阅[使用基于 Private Service Connect 的专用私有端点进行在线推理](../../machine-learning/predictions/private-service-connect.md)。
- 如需详细了解自行部署的模型，请参阅[自行部署的模型概览](self-deployed-models.md)。
- 如需详细了解 Model Garden，请参阅 [Model Garden 概览](explore-models.md)。
- 如需详细了解如何部署模型，请参阅[使用 Model Garden 中的模型](use-models.md)。
- [使用 Gemma 开放模型](../open-models/use-gemma.md)
- [使用 Llama 开放模型](../open-models/use-llama.md)
- [使用 Hugging Face 开放模型](../open-models/use-hugging-face-models.md)
