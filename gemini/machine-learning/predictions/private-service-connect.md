---
title: "使用基于 Private Service Connect 的专用私有端点进行在线推理"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/private-service-connect?hl=zh-cn
---

本页信息适用于自定义训练模型和 AutoML 模型。如需了解 Model Garden 部署，请参阅[使用 Model Garden 中的模型](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/model-garden/use-models?hl=zh-cn#deploy_a_model_to_a_private_endpoint)。

借助 Private Service Connect，您可以部署自定义训练的 Gemini Enterprise Agent Platform 模型，并安全地为多个使用方项目和 VPC 网络提供在线推理服务，而无需公共 IP 地址、公共互联网访问权限或明确对等互连的内部 IP 地址范围。

对于有以下要求的在线推理应用场景，我们建议使用 Private Service Connect：

- 要求使用安全的专用连接
- 要求低延迟
- 无需可供公开访问

> **注意**：经过调优的 Gemini 模型只能部署到共享公共端点，而不能部署到 Private Service Connect 端点。

Private Service Connect 使用 VPC 网络中的转发规则将流量单向发送到 Agent Platform 在线推理服务。转发规则会连接到一个[服务连接](https://docs.cloud.google.com/vpc/docs/private-service-connect?hl=zh-cn#service-attachments)，该服务连接可将 Agent Platform 服务公开给您的 VPC 网络。如需了解详情，请参阅[关于通过 Private Service Connect 访问 Agent Platform 服务](../general/psc-endpoints.md)。
如需详细了解如何设置 Private Service Connect，请参阅虚拟私有云 (VPC) 文档中的 [Private Service Connect 概览](https://docs.cloud.google.com/vpc/docs/private-service-connect?hl=zh-cn)。

专用端点同时支持 HTTP 和 gRPC 通信协议。对于 gRPC 请求，必须包含 x-vertex-ai-endpoint-id 标头，以便正确识别端点。支持以下 API：

- 预测
- RawPredict
- StreamRawPredict
- Chat Completion（仅限 Model Garden）

您可以使用 Agent Platform SDK for Python 向专用端点发送在线推理请求。如需了解详情，请参阅[获取在线推理结果](../../index.md#get-online-inferences)。

## 所需的角色

如需获得创建 Private Service Connect 端点所需的权限，请让管理员向您授予项目的 [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.user) (`roles/aiplatform.user`) IAM 角色。

 如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

此预定义角色包含创建 Private Service Connect 端点所需的 `aiplatform.endpoints.create` 权限。

您也可以使用[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取此权限。

如需详细了解 Gemini Enterprise Agent Platform 角色和权限，请参阅[使用 IAM 进行 Agent Platform 访问权限控制](../general/access-control.md)和 [Gemini Enterprise Agent Platform IAM 权限](../general/iam-permissions.md)。

## 创建在线推理端点

使用以下任一方法创建启用了 Private Service Connect 的在线推理端点。

Private Service Connect 端点的默认请求超时时间为 10 分钟。在 Agent Platform SDK for Python 中，您可以根据需要指定新的 [`inference_timeout`](../../reference/rest/v1/projects.locations.endpoints.md#ClientConnectionConfig) 值来指定其他请求超时时间，如以下示例所示。最长超时时间值为 3600 秒（1 小时）。

### 控制台

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**在线预测**页面。

   [转到在线预测](https://console.cloud.google.com/agent-platform/online-prediction/endpoints?hl=zh-cn)
2. 点击**创建**。
3. 为端点提供一个显示名称。
4. 选择 radio_button_checked **专用**。
5. 选择 radio_button_checked **Private Service Connect**。
6. 点击**选择项目 ID**。
7. 选择要添加到端点许可清单的项目。
8. 点击**继续**。
9. 选择模型规范。如需了解详情，请参阅[将模型部署到端点](../general/deployment.md)。
10. 点击**创建**以创建端点并将模型部署到该端点。
11. 记下响应中的端点 ID。

### API

### REST

在使用任何请求数据之前，请先进行以下替换：

- `VERTEX_AI_PROJECT_ID`：要在其中创建在线预测端点的 Google Cloud 项目的 ID。
- `REGION`：您使用 Gemini Enterprise Agent Platform 的区域。
- `VERTEX_AI_ENDPOINT_NAME`：在线预测端点的显示名称。
- `ALLOWED_PROJECTS`：以英文逗号分隔的 Google Cloud 项目 ID 的列表，每个项目 ID 都用英文引号括起来，例如 `["PROJECTID1", "PROJECTID2"]`。
      如果某个项目未包含在此列表中，您将无法从该项目向 Agent Platform 端点发送预测请求。请务必在此列表中添加 `VERTEX_AI_PROJECT_ID`，以便您能够从端点所在的同一项目中调用该端点。
- `INFERENCE_TIMEOUT_SECS`：（可选）可选 `inferenceTimeout` 字段中的秒数。

HTTP 方法和网址：

```
POST https://REGION-aiplatform.googleapis.com/v1/projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints
```

请求 JSON 正文：

```
{
  "displayName": "VERTEX_AI_ENDPOINT_NAME",
  "privateServiceConnectConfig": {
    "enablePrivateServiceConnect": true,
    "projectAllowlist": ["ALLOWED_PROJECTS"]
  },
  "clientConnectionConfig": {
    "inferenceTimeout": "INFERENCE_TIMEOUT_SECSs"
  }
}
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://REGION-aiplatform.googleapis.com/v1/projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://REGION-aiplatform.googleapis.com/v1/projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "name": "projects/VERTEX_AI_PROJECT_NUMBER/locations/REGION/endpoints/ENDPOINT_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateEndpointOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-11-05T17:45:42.812656Z",
      "updateTime": "2020-11-05T17:45:42.812656Z"
    }
  }
}
```

记下 `ENDPOINT_ID`。

### Python

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../start/client-libraries.md)中的 Python 设置说明执行操作。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

替换以下内容：

- `VERTEX_AI_PROJECT_ID`：要在其中创建在线推理端点的 Google Cloud 项目的 ID
- `REGION`：您使用 Gemini Enterprise Agent Platform 的区域
- `VERTEX_AI_ENDPOINT_NAME`：在线推理端点的显示名称
- `ALLOWED_PROJECTS`：以英文逗号分隔的 Google Cloud项目 ID 的列表，每个项目 ID 都用英文引号括起来。例如 `["PROJECTID1", "PROJECTID2"]`。
  如果某个项目未包含在此列表中，您将无法从该项目向 Agent Platform 端点发送推理请求。请务必在此列表中添加 `VERTEX_AI_PROJECT_ID`，以便您可以从端点所在的同一项目中调用该端点。
- `INFERENCE_TIMEOUT_SECS`：（可选）可选 [`inference_timeout`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint?hl=zh-cn#google_cloud_aiplatform_Endpoint_create) 值中的秒数。

```python
PROJECT_ID = "VERTEX_AI_PROJECT_ID"
REGION = "REGION"
VERTEX_AI_ENDPOINT_NAME = "VERTEX_AI_ENDPOINT_NAME"
INFERENCE_TIMEOUT_SECS = "INFERENCE_TIMEOUT_SECS"

from google.cloud import aiplatform

aiplatform.init(project=PROJECT_ID, location=REGION)

# Create the forwarding rule in the consumer project
psc_endpoint = aiplatform.PrivateEndpoint.create(
display_name=VERTEX_AI_ENDPOINT_NAME,
project=PROJECT_ID,
location=REGION,
private_service_connect_config=aiplatform.PrivateEndpoint.PrivateServiceConnectConfig(
    project_allowlist=["ALLOWED_PROJECTS"],
    ),
inference_timeout=INFERENCE_TIMEOUT_SECS,
)
```

记下返回的端点 URI 末尾的 `ENDPOINT_ID`：

```python
INFO:google.cloud.aiplatform.models:To use this PrivateEndpoint in another session:
INFO:google.cloud.aiplatform.models:endpoint = aiplatform.PrivateEndpoint('projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints/ENDPOINT_ID')
```

## 使用 PSC 自动化功能创建在线推理端点

在线推理服务与[服务连接自动化](https://docs.cloud.google.com/vpc/docs/about-service-connectivity-automation?hl=zh-cn)功能相集成，可让您通过 PSC 自动化功能配置推理端点。此方法可自动创建 PSC 端点，从而简化流程，尤其适合没有权限在项目中创建转发规则等网络资源的机器学习开发者使用。

首先，网络管理员必须建立[服务连接政策](https://docs.cloud.google.com/vpc/docs/about-service-connection-policies?hl=zh-cn)。每个项目和网络只需配置该政策一次，即可授权 Gemini Enterprise Agent Platform（服务类 `gcp-vertexai`）在相应项目和网络中生成 PSC 端点。

接下来，您便可以使用 PSC 自动化配置创建端点，然后部署您的模型。部署完成后，您可以在端点中查看相关的 PSC 端点信息。

### 限制

- PSC 自动化配置的区域级上限为 500 个端点。
- 如果没有模型已部署到端点或正在部署到端点，系统会清除相应的 PSC 自动化结果。完成清理并在之后部署模型后，新的自动化结果会采用不同的 IP 地址和转发规则。

### 创建服务连接政策

您必须是网络管理员才能创建[服务连接政策](https://docs.cloud.google.com/vpc/docs/about-service-connection-policies?hl=zh-cn)。
必须创建服务连接政策才能授权 Agent Platform 在您的网络中创建 PSC 端点。如果没有有效的政策，自动化操作会失败并显示 `CONNECTION_POLICY_MISSING` 错误。

1. 创建服务连接政策。

   ```bash
   gcloud network-connectivity service-connection-policies create POLICY_NAME \
       --project=VPC_PROJECT \
       --network=projects/PROJECT_ID/global/networks/NETWORK_NAME \
       --service-class=gcp-vertexai --region=REGION --subnets=PSC_SUBNETS
   ```

  - `POLICY_NAME`：用户指定的政策名称。
  - `PROJECT_ID`：要在其中创建 Gemini Enterprise Agent Platform 资源的服务项目的 ID。
  - `VPC_PROJECT`：您的客户端 VPC 所在的项目的 ID。
    对于单个 VPC 设置，该项目与 `$PROJECT` 相同。对于共享 VPC 设置，这是 VPC 宿主项目。
  - `NETWORK_NAME`：要部署到的网络的名称。
  - `REGION`：网络所在的区域。
  - `PSC_SUBNETS`：要使用的 Private Service Connect 子网。

2. 查看服务连接政策。

   ```verilog
   gcloud network-connectivity service-connection-policies list \
       --project=VPC_PROJECT --region=REGION
   ```

   对于单个 VPC 设置，如以下示例所示：

   ```verilog
       gcloud network-connectivity service-connection-policies create test-policy \
           --network=default \
           --project=YOUR_PROJECT_ID \
           --region=us-central1 \
           --service-class=gcp-vertexai \
           --subnets=default \
           --psc-connection-limit=500 \
           --description=test
   ```

### 使用 PSC 自动化配置创建在线推理端点

检查 `PSCAutomationConfig` 以确保 `projectId` 在许可名单中。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `REGION`：要在其中使用 Agent Platform 的区域。
- `VERTEX_AI_PROJECT_ID`：要在其中创建在线推理端点的 Google Cloud 项目的 ID。
- `VERTEX_AI_ENDPOINT_NAME`：在线预测端点的显示名称。
- `NETWORK_NAME`：完整资源名称，包括项目 ID，而不是项目编号。

HTTP 方法和网址：

```
POST https://REGION-aiplatform.googleapis.com/v1/projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints
```

请求 JSON 正文：

```
{
  {
    displayName: "VERTEX_AI_ENDPOINT_NAME",
    privateServiceConnectConfig: {
      enablePrivateServiceConnect: true,
      projectAllowlist: ["VERTEX_AI_PROJECT_ID"],
      pscAutomationConfigs: [
        { "project_id": "VERTEX_AI_PROJECT_ID", "network": "projects/VERTEX_AI_PROJECT_ID/global/networks/NETWORK_NAME" },
      ],
    },
  },
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://REGION-aiplatform.googleapis.com/v1/projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://REGION-aiplatform.googleapis.com/v1/projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "name": "projects/VERTEX_AI_PROJECT_NUMBER/locations/REGION/endpoints/ENDPOINT_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateEndpointOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-11-05T17:45:42.812656Z",
      "updateTime": "2020-11-05T17:45:42.812656Z"
    }
  }
}
```

记下 `ENDPOINT_ID`。

### Python

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../start/client-libraries.md)中的 Python 设置说明执行操作。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

替换以下内容：

- `VERTEX_AI_PROJECT_ID`：要在其中创建在线推理端点的 Google Cloud 项目的 ID
- `REGION`：您使用 Gemini Enterprise Agent Platform 的区域
- `VERTEX_AI_ENDPOINT_NAME`：在线推理端点的显示名称
- `NETWORK_NAME`：完整资源名称，包括项目 ID，而不是项目编号。

```python
PROJECT_ID = "VERTEX_AI_PROJECT_ID"
REGION = "REGION"
VERTEX_AI_ENDPOINT_NAME = "VERTEX_AI_ENDPOINT_NAME"

from google.cloud import aiplatform

aiplatform.init(project=PROJECT_ID, location=REGION)

config =
aiplatform.compat.types.service_networking.PrivateServiceConnectConfig(
        enable_private_service_connect=True,
        project_allowlist="VERTEX_AI_PROJECT_ID"
        psc_automation_configs=[
            aiplatform.compat.types.service_networking.PSCAutomationConfig(
                project_id="VERTEX_AI_PROJECT_ID"
network=projects/"VERTEX_AI_PROJECT_ID"/global/networks/"NETWORK_NAME",
            )
        ]
    )
psc_endpoint = aiplatform.PrivateEndpoint.create(
     display_name="VERTEX_AI_ENDPOINT_NAME"
     private_service_connect_config=config,
)
```

## 部署模型

创建启用了 Private Service Connect 的在线推理端点后，请按照[将模型部署到端点](../general/deployment.md#deploy_a_model_to_an_endpoint)部分所述的步骤将模型部署到该端点。

## 手动创建 PSC 端点

如需手动将 VPC 网络连接到在线推理端点，您必须获取服务连接 URI、创建转发规则并获取内部 IP 地址。

### 获取服务连接 URI

部署模型时，系统会为在线推理端点创建服务连接。此服务连接代表向您的 VPC 网络公开的 Agent Platform 在线推理服务。运行 [`gcloud ai endpoints describe` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/describe?hl=zh-cn)以获取服务连接 URI。

1. 仅列出端点详细信息中的 `serviceAttachment` 值：

   ```bash
   gcloud ai endpoints describe ENDPOINT_ID \
   --project=VERTEX_AI_PROJECT_ID \
   --region=REGION \
   | grep -i serviceAttachment
   ```

   替换以下内容：

   输出类似于以下内容：

   ```
   serviceAttachment: projects/ac74a9f84c2e5f2a1-tp/regions/us-central1/serviceAttachments/gkedpm-c6e6a854a634dc99472bb802f503c1
   ```

  - `ENDPOINT_ID`：在线推理端点的 ID
  - `VERTEX_AI_PROJECT_ID`：在其中创建了在线推理端点的 Google Cloud 项目的 ID
  - `REGION`：相应请求对应的区域

2. 记下 `serviceAttachment` 字段中的整个字符串。这便是服务连接 URI。

### 创建转发规则

您可以预留一个内部 IP 地址，然后使用该地址[创建转发规则](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-services?hl=zh-cn#create-endpoint)。如需创建转发规则，您需要用到上一步中的服务连接 URI。

1. 如需为转发规则预留内部 IP 地址，请使用 [`gcloud compute addresses create` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/compute/addresses/create?hl=zh-cn)：

   ```bash
   gcloud compute addresses create ADDRESS_NAME \
   --project=VPC_PROJECT_ID \
   --region=REGION \
   --subnet=SUBNETWORK \
   --addresses=INTERNAL_IP_ADDRESS
   ```

   替换以下内容：

  - `ADDRESS_NAME`：内部 IP 地址的名称
  - `VPC_PROJECT_ID`：托管您的 VPC 网络的 Google Cloud 项目的 ID。如果您的在线推理端点和 Private Service Connect 转发规则托管在同一项目中，请为此参数使用 `VERTEX_AI_PROJECT_ID`。
  - `REGION`：要在其中创建 Private Service Connect 转发规则的 Google Cloud 区域
  - `SUBNETWORK`：包含相应 IP 地址的 VPC 子网的名称
  - `INTERNAL_IP_ADDRESS`：要预留的内部 IP 地址。此参数是可选的。

    - 如果指定了此参数，则 IP 地址必须在子网的主要 IP 地址范围内。该 IP 地址可以是 [RFC 1918](https://datatracker.ietf.org/doc/html/rfc1918) 地址，也可以是具有非 RFC 范围的子网。
    - 如果省略此参数，系统会自动分配一个内部 IP 地址。
    - 如需了解详情，请参阅[预留新的静态内部 IPv4 或 IPv6 地址](https://docs.cloud.google.com/vpc/docs/reserve-static-internal-ip-address?hl=zh-cn#reservenewip)。

2. 如需验证 IP 地址是否已预留，请使用 [`gcloud compute addresses list` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/compute/addresses/list?hl=zh-cn)：

   ```bash
   gcloud compute addresses list --filter="name=(ADDRESS_NAME)" \
   --project=VPC_PROJECT_ID
   ```

   在响应中，验证 IP 地址是否显示为 `RESERVED` 状态。
3. 如需创建转发规则并将其指向在线推理服务连接，请使用 [`gcloud compute forwarding-rules create` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/compute/forwarding-rules/create?hl=zh-cn)：

   ```bash
   gcloud compute forwarding-rules create PSC_FORWARDING_RULE_NAME \
       --address=ADDRESS_NAME \
       --project=VPC_PROJECT_ID \
       --region=REGION \
       --network=VPC_NETWORK_NAME \
       --target-service-attachment=SERVICE_ATTACHMENT_URI
   ```

   替换以下内容：

  - `PSC_FORWARDING_RULE_NAME`：转发规则的名称
  - `VPC_NETWORK_NAME`：要在其中创建端点的 VPC 网络的名称
  - `SERVICE_ATTACHMENT_URI`：您先前记下的服务连接

4. 如需验证服务连接是否接受端点，请使用 [`gcloud compute forwarding-rules describe` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/compute/forwarding-rules/describe?hl=zh-cn)：

   ```bash
   gcloud compute forwarding-rules describe PSC_FORWARDING_RULE_NAME \
   --project=VPC_PROJECT_ID \
   --region=REGION
   ```

   在响应中，验证 `pscConnectionStatus` 字段是否显示 `ACCEPTED` 状态。

### 获取内部 IP 地址

如果您在创建转发规则时未指定 `INTERNAL_IP_ADDRESS` 的值，可以使用 [`gcloud compute forwarding-rules describe` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/compute/forwarding-rules/describe?hl=zh-cn)获取自动分配的地址：

```bash
gcloud compute forwarding-rules describe PSC_FORWARDING_RULE_NAME \
--project=VERTEX_AI_PROJECT_ID \
--region=REGION \
| grep -i IPAddress
```

替换以下内容：

- `VERTEX_AI_PROJECT_ID`：您的项目 ID
- `REGION`：相应请求对应的区域的名称

## 可选：从 PSC 自动化结果中获取 PSC 端点

您可以从推理端点获取生成的 IP 地址和转发规则。示例如下：

```bash
"privateServiceConnectConfig": {
  "enablePrivateServiceConnect": true,
  "projectAllowlist": [
    "your-project-id",
  ],
  "pscAutomationConfigs": [
    {
      "projectId": "your-project-id",
      "network": "projects/your-project-id/global/networks/default",
      "ipAddress": "10.128.15.209",
      "forwardingRule": "https://www.googleapis.com/compute/v1/projects/your-project-id/regions/us-central1/forwardingRules/sca-auto-fr-47b0d6a4-eaff-444b-95e6-e4dc1d10101e",
      "state": "PSC_AUTOMATION_STATE_SUCCESSFUL"
    },
  ]
}
```

以下是一些错误处理详情。

- 自动化操作失败不会影响模型部署的结果。
- 系统会在状态中指明操作是成功还是失败。

  - 如果成功，系统会显示 IP 地址和转发规则。
  - 如果未成功，系统会显示一条错误消息。

- 如果没有模型已部署到端点或正在部署到端点，系统会移除相应的自动化配置。如果之后又部署了模型，则 IP 地址和转发规则都会发生变化。
- 系统不会恢复失败的自动化操作。如果自动化操作失败，您仍然可以手动创建 PSC 端点，详情请参阅[手动创建 PSC 端点](../../index.md#create-psc-endpoint-manually)。

## 获取在线推理结果

从启用了 Private Service Connect 的端点获取在线推理结果与从公共端点[获取在线推理结果](get-online-predictions.md)类似，但需要注意以下事项：

- 必须从创建在线推理端点时在 `projectAllowlist` 中指定的项目发送请求。
- 如果未启用[全球访问权限](https://cloud.google.com/blog/products/networking/access-managed-services-globally-with-private-service-connect?hl=zh-cn)，则必须从同一区域发送请求。
- 由于 Private Service Connect 端点使用的内部 IP 地址只能在 VPC 网络内路由，因此您无法直接从公共网络或外部网络（例如未连接的本地开发机器或默认 Cloud Shell 会话）发送请求。如需从本地机器或外部网络发送请求，请使用以下方法之一将流量路由到使用方 VPC 网络：

  - 配置混合网络连接（例如 Cloud VPN 或 Cloud Interconnect），该连接在与端点相同的 VPC 网络中终止。如需了解混合路由、DNS、子网通告和防火墙要求，请参阅[从混合网络访问端点](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-services?hl=zh-cn#on-premises)和[部署注意事项](../general/psc-endpoints.md#deployment-considerations)。
  - 通过部署在使用方 VPC 网络内的中间代理或堡垒主机（例如 Compute Engine 虚拟机实例）路由请求。
  - 使用 [Private Service Connect 网络端点组 (NEG) 后端](../../index.md#custom-certificate-support-tls)配置外部区域级应用负载均衡器。

- 有两个开放端口：使用 TLS 协议的 443 端口（使用自签名证书）以及不使用 TLS 协议的 80 端口。这两个端口均支持 HTTP 和 gRPC。所有流量都保留在您的专用网络中，不会经过公共互联网。
- 最佳做法是配合从 Gemini Enterprise Agent Platform 在线推理服务获取的自签名证书来使用 HTTPS，或者部署您自己的自签名证书。
- 如需获取推理结果，必须使用端点的静态 IP 地址建立连接，除非为内部 IP 地址创建了 DNS 记录。例如，将 [`predict`](../../reference/rest/v1/projects.locations.endpoints/predict.md) 请求发送到以下端点：

  ```
  http://INTERNAL_IP_ADDRESS/v1/projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints/ENDPOINT_ID:predict
  ```

  将 `INTERNAL_IP_ADDRESS` 替换为您之前预留的内部 IP 地址。
- 对于 gRPC 请求：为确保正确识别 gRPC 请求的端点，必须添加标头 `x-vertex-ai-endpoint-id`。之所以必须这样做是因为对于 gRPC 通信，端点信息不会在请求路径中传递。

### 为内部 IP 地址创建 DNS 记录

我们建议您创建 DNS 记录，这样无需指定内部 IP 地址，便可从端点获取在线推理结果。

如需了解详情，请参阅[配置 DNS 的其他方法](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-services?hl=zh-cn#other-dns)。

1. 使用 [`gcloud dns managed-zones create` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/dns/managed-zones/create?hl=zh-cn)创建专用 DNS 区域。此区域与在其中创建了转发规则的 VPC 网络相关联。

   ```bash
   DNS_NAME_SUFFIX="prediction.p.vertexai.goog."  # DNS names have "." at the end.
   gcloud dns managed-zones create ZONE_NAME \
   --project=VPC_PROJECT_ID \
   --dns-name=$DNS_NAME_SUFFIX \
   --networks=VPC_NETWORK_NAME \
   --visibility=private \
   --description="A DNS zone for Agent Platform endpoints using Private Service Connect."
   ```

   替换以下内容：

  - `ZONE_NAME`：DNS 区域的名称

2. 如需在相应区域中创建 DNS 记录，请使用 [`gcloud dns record-sets create` 命令](https://docs.cloud.google.com/sdk/gcloud/reference/dns/record-sets/create?hl=zh-cn)：

   ```bash
   DNS_NAME=ENDPOINT_ID-REGION-VERTEX_AI_PROJECT_NUMBER.$DNS_NAME_SUFFIX
   gcloud dns record-sets create $DNS_NAME \
   --rrdatas=INTERNAL_IP_ADDRESS \
   --zone=ZONE_NAME \
   --type=A \
   --ttl=60 \
   --project=VPC_PROJECT_ID
   ```

   替换以下内容：

   现在，您可以向以下端点发送 [`predict`](../../reference/rest/v1/projects.locations.endpoints/predict.md) 请求：

   ```bash session
   http://ENDPOINT_ID-REGION-VERTEX_AI_PROJECT_NUMBER.prediction.p.vertexai.goog/v1/projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints/ENDPOINT_ID:predict
   ```

  - `VERTEX_AI_PROJECT_NUMBER`：您的 `VERTEX_AI_PROJECT_ID` 项目的项目编号。您可以在 Google Cloud 控制台中找到此项目编号。如需了解详情，请参阅[识别项目](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifying_projects)。
  - `INTERNAL_IP_ADDRESS`：在线推理端点的内部 IP 地址

## 支持传输层安全协议 (TLS) 证书

Gemini Enterprise Agent Platform 在线推理使用自签名证书进行保护。
由于此证书不是由受信任的 CA（证书授权机构）签名的，因此尝试建立 HTTPS 连接的客户端必须明确配置为信任此证书。从 Gemini Enterprise Agent Platform 在线推理端点获取的自签名证书有效期为 10 年。由于此证书并非特定端点所独有，因此单个证书可用于所有受信任证书存储区集成。以下是与 Gemini Enterprise Agent Platform 在线推理建立 HTTPS 连接所需的简要步骤：

1. **配置 DNS**：自签名证书包含主体备用名称 (SAN) `*.prediction.p.vertexai.goog`。您必须在网络中创建符合此格式的 DNS 记录。

   如需了解实现详情，请参阅[为内部 IP 地址创建 DNS 记录](../../index.md#create-dns-record)。
2. **建立客户端信任**：客户端必须下载自签名证书并将其添加到本地受信任证书存储区。
3. **建立 HTTPS 连接**：与 Gemini Enterprise Agent Platform 在线推理建立 HTTPS 连接需要使用完全限定域名 (FQDN)。这是必要的，因为该服务使用对域名 `*.prediction.p.vertexai.goog` 有效的通配符 SSL 证书。

以下步骤演示了如何在基于 Debian 的 Linux 系统（例如 Debian 11 和 Ubuntu）上下载 Gemini Enterprise Agent Platform 在线推理证书并将其添加到本地受信任证书存储区。

1. 更新操作系统软件包并安装 OpenSSL：

   ```bash
   sudo apt update && sudo apt install openssl
   ```
2. 在您的主目录中运行以下命令，以下载 Gemini Enterprise Agent Platform 在线推理证书并将其保存到当前目录中名为 `vertex_certificate.crt` 的文件中。进行以下替换：

   ```bash
   openssl s_client -showcerts -connect \
   ENDPOINT_ID-REGION-VERTEX_AI_PROJECT_NUMBER.prediction.p.vertexai.goog:443 </dev/null | \
   openssl x509 -outform pem -out vertex_certificate.crt
   ```

  - `ENDPOINT_ID`：所部署模型端点的 ID
  - `REGION`：您的端点所在的区域
  - `VERTEX_AI_PROJECT_NUMBER`：您的项目的项目编号。您可以在 Google Cloud 控制台中找到此项目编号。如需了解详情，请参阅[识别项目](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifying_projects)。

3. 将证书移至系统的受信任证书存储区：

   ```bash
   sudo mv vertex_certificate.crt /usr/local/share/ca-certificates
   ```
4. 更新 Certificate Manager 的受信任 CA 列表。您应该会看到确认已添加一个证书的输出。

   ```bash
   sudo update-ca-certificates
   ```
5. 向以下网址发送 `predict` 请求，并进行以下替换：

   ```bash
   https://ENDPOINT_ID-REGION-VERTEX_AI_PROJECT_NUMBER.prediction.p.vertexai.goog/v1/projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints/ENDPOINT_ID:predict
   ```

  - `INTERNAL_IP_ADDRESS`：您的在线推理端点的内部 IP 地址
  - `VERTEX_AI_PROJECT_ID`：您的项目的项目 ID

## 对 TLS 的自定义证书支持

对于需要精确控制 Gemini Enterprise Agent Platform 在线推理端点的证书管理和轮替的组织，您可以配合外部或内部区域级 Google Cloud应用负载均衡器 (HTTPS) 使用客户管理的证书。

以下是简要的部署步骤：

1. 通过以下任一方式创建证书：

  - **为自定义网域生成自签名证书（或使用您的 CA）。**
    自定义域名无需遵循特定格式。
  - **使用 [Certificate Manager](https://docs.cloud.google.com/certificate-manager/docs/overview?hl=zh-cn) 获取 Google 管理的证书。**
    Google 管理的证书对支持的域名长度有限制。如需了解详情，请参阅 [Google 管理的证书的域名长度限制](https://docs.cloud.google.com/certificate-manager/docs/quotas?hl=zh-cn#domain_name_length_limitations_for_google-managed_certificates)。

2. 部署区域级应用负载均衡器 (HTTPS)：

  - 配置[负载均衡器](https://docs.cloud.google.com/load-balancing/docs/l7-internal?hl=zh-cn)，使其 HTTPS 前端使用客户管理的证书。
  - 将后端服务设置为 [Private Service Connect (PSC) 网络端点组 (NEG)](https://docs.cloud.google.com/vpc/docs/access-apis-managed-services-private-service-connect-backends?hl=zh-cn#neg-published-service)。此 NEG 将指向您的 Gemini Enterprise Agent Platform 模型端点通过服务连接点所发布的服务。

3. 配置 DNS：

  - 将 A 记录添加到您的 DNS 区域。该区域可以是公开区域，也可以是不公开区域。
  - 此记录必须将您的完全限定自定义网域（例如 `example.com`）映射到区域级应用负载均衡器的 IP 地址。

4. 更新本地受信任证书存储区：

  - 为了让客户端能够对服务器进行身份验证，必须将应用负载均衡器的证书（或其颁发 CA）导入到本地受信任证书存储区中。

现在，您可以向完全限定自定义网域发送预测请求：

```bash
https://example.com/v1/projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints/ENDPOINT_ID:predict
```

## 获取在线推理结果的示例

以下部分提供的示例展示了如何使用 Python 发送 [predict](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PrivateEndpoint?hl=zh-cn#google_cloud_aiplatform_PrivateEndpoint_predict) 请求。

### 第一个示例

```python
psc_endpoint = aiplatform.PrivateEndpoint("projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints/ENDPOINT_ID")
REQUEST_FILE = "PATH_TO_INPUT_FILE"
import json

import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

with open(REQUEST_FILE) as json_file:
    data = json.load(json_file)
    response = psc_endpoint.predict(
        instances=data["instances"], endpoint_override=INTERNAL_IP_ADDRESS
    )
print(response)
```

将 `PATH_TO_INPUT_FILE` 替换为包含请求输入的 JSON 文件的路径。

### 第二个示例

```python
import json
import requests
import urllib3
import google.auth.transport.requests

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

REQUEST_FILE = "PATH_TO_INPUT_FILE"

# Programmatically get credentials and generate an access token
creds, project = google.auth.default()
auth_req = google.auth.transport.requests.Request()
creds.refresh(auth_req)
access_token = creds.token
# Note: the credential lives for 1 hour by default
# After expiration, it must be refreshed
# See https://cloud.google.com/docs/authentication/token-types#access-tokens
# for token lifetimes.

with open(REQUEST_FILE) as json_file:
    data = json.load(json_file)
    url = "https://INTERNAL_IP_ADDRESS/v1/projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints/ENDPOINT_ID:predict"
    headers = {
      "Content-Type": "application/json",
      "Authorization": f"Bearer {access_token}"  # Add access token to headers
    }
    payload = {
      "instances": data["instances"],
    }

response = requests.post(url, headers=headers, json=payload, verify=False)

print(response.json())
```

### 第三个示例

以下示例展示了如何使用 Python 向 DNS 区域发送 [predict](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PrivateEndpoint?hl=zh-cn#google_cloud_aiplatform_PrivateEndpoint_predict) 请求：

```python
REQUEST_FILE = "PATH_TO_INPUT_FILE"
import json

import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

with open(REQUEST_FILE) as json_file:
    data = json.load(json_file)
    response = psc_endpoint.predict(
        instances=data["instances"], endpoint_override=DNS_NAME
    )
print(response)
```

将 `DNS_NAME` 替换为您在 `gcloud dns record-sets create` 命令中指定的 DNS 名称。

## 最佳做法

部署新端点时，服务连接可能会更新。在进行推理调用之前，请务必检查服务连接和 PSC 端点状态。以下是执行此操作的最佳实践：

- 如果某个端点没有活跃的部署，Gemini Enterprise Agent Platform 可能会删除服务连接并重新创建它。重新创建服务连接时，请确保 PSC 端点处于已连接状态（通过重新创建转发规则）。
- 如果端点具有活跃的已部署模型，则服务连接不会发生变化。如需保留服务连接，请在取消部署旧版本之前，创建流量拆分并逐渐将流量迁移到新模型版本。
- Gemini Enterprise Agent Platform 允许每个服务连接点最多有 1,000 个连接。
- 转发规则也有配额限制。如需了解详情，请参阅 [Cloud Load Balancing 配额和限制](https://docs.cloud.google.com/load-balancing/docs/quotas?hl=zh-cn#forwarding_rules)。

## 限制

启用了 Private Service Connect 的 Agent Platform 端点有下面一些局限性：

- 不支持部署经过调优的 Gemini 模型。
- 不支持从端点内部发出的专用出站流量。由于 Private Service Connect 转发规则是单向的，因此您无法在容器内访问其他专用Google Cloud 工作负载。
- 端点的 `projectAllowlist` 值无法更改。
- 不支持 Vertex Explainable AI。
- 在删除某个端点之前，您必须先从该端点中取消部署模型。
- 如果所有模型都已取消部署且该状态持续时间超过 10 分钟，则系统可能会删除相应服务连接。检查 [Private Service Connect 连接状态](https://docs.cloud.google.com/python/docs/reference/compute/latest/google.cloud.compute_v1.types.ForwardingRule.PscConnectionStatus?hl=zh-cn)；如果状态为 `CLOSED`，请重新创建转发规则。
- 删除端点后，您在最多 7 天内无法重复使用该端点名称。
- 一个项目的 Private Service Connect 配置中最多可以包含 10 个不同的 `projectAllowlist` 值。

## 后续步骤

- [将模型部署到端点](../general/deployment.md)
- [获取在线推理结果](get-online-predictions.md)
