---
title: "为流水线配置 Private Service Connect 接口"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-private-service-connect?hl=zh-cn
---

您可以使用 *Private Service Connect 接口*为流水线运行配置专用连接。Google 建议使用 Gemini Enterprise Agent Platform Private Service Connect 进行专用连接，因为它可以减少 IP 地址耗尽的可能性，并支持传递对等互连。

Gemini Enterprise Agent Platform Pipelines 使用底层 Private Service Connect 接口基础架构进行训练，以将连接详细信息传递给自定义训练作业。如需详细了解将 Private Service Connect 接口与自定义训练搭配使用的限制和价格，请参阅[将 Private Service Connect 接口用于 Gemini Enterprise Agent Platform 训练](../training/psc-i-egress.md)。

## 限制

Private Service Connect 接口不支持外部 IP 地址。

## 价格

如需了解 Private Service Connect 接口的价格，请参阅[所有网络价格](https://cloud.google.com/vpc/network-pricing?hl=zh-cn)页面。

## 准备工作

如需将 Private Service Connect 接口与 Agent Platform Pipelines 搭配使用，您必须先[为 Gemini Enterprise Agent Platform 资源设置 Private Service Connect 接口](../general/vpc-psc-i-setup.md)。

## 创建具有 Private Service Connect 接口的流水线运行

如需创建流水线运行作业，您必须先创建流水线规范。流水线规范是一种内存中对象，您可以通过转换已编译的流水线定义来创建该对象。

### 创建流水线规范

按照以下说明创建内存中流水线规范，之后您可以使用该规范来创建流水线运行：

1. 定义流水线并将其编译为 YAML 文件。如需详细了解如何定义和编译流水线，请参阅[构建流水线](build-pipeline.md)。
2. 使用以下代码示例将已编译的流水线 YAML 文件转换为内存中流水线规范。

   ```python
   import yaml
   with open("COMPILED_PIPELINE_PATH", "r") as stream:
     try:
       pipeline_spec = yaml.safe_load(stream)
       print(pipeline_spec)
     except yaml.YAMLError as exc:
       print(exc)
   ```

   将 `COMPILED_PIPELINE_PATH` 替换为已编译的流水线 YAML 文件的本地路径。

### 创建流水线运行

使用以下示例创建使用 Private Service Connect 接口的流水线运行：

### Python

如需使用 Agent Platform SDK for Python 创建具有 Private Service Connect 接口的流水线运行，请使用 `aiplatform_v1/services/pipeline_service` 定义配置运行。

```python
# Import aiplatform and the appropriate API version v1
from google.cloud import aiplatform, aiplatform_v1

# Initialize the Vertex SDK using PROJECT_ID and LOCATION
aiplatform.init(project="PROJECT_ID", location="LOCATION")

# Create the API endpoint
client_options = {
"api_endpoint": f"LOCATION-aiplatform.googleapis.com"
}

# Initialize the PipelineServiceClient
client = aiplatform_v1.PipelineServiceClient(client_options=client_options)

PSCI_INTERFACE_CONFIG = {
    "network_attachment": "NETWORK_ATTACHMENT_NAME",
    "dns_peering_configs": [
      {
        "domain": "DNS_DOMAIN",
        "target_project": "TARGET_PROJECT",
        "target_network": "TARGET_NETWORK"
      }
    ]
}

# Construct the request
request = aiplatform_v1.CreatePipelineJobRequest(
parent=f"projects/PROJECT_ID/locations/LOCATION",
pipeline_job=aiplatform_v1.PipelineJob(
    display_name="DISPLAY_NAME",
    pipeline_spec=PIPELINE_SPEC,
    runtime_config=aiplatform_v1.PipelineJob.RuntimeConfig(
        gcs_output_directory="OUTPUT_DIRECTORY",
    ),
    psc_interface_config=aiplatform_v1.PscInterfaceConfig(
        PSCI_INTERFACE_CONFIG
    ),
)

# Make the API call
response = client.create_pipeline_job(request=request)

# Print the response
print(response)
```

替换以下内容：

- `PROJECT_ID`：您要在其中创建流水线运行的项目的 ID。
- `LOCATION`：要在其中创建流水线运行的区域。
- `DISPLAY_NAME`：流水线作业的名称。显示名称的长度上限为 128 个 UTF-8 字符。
- `PIPELINE_SPEC`：您在[创建流水线规范](../../index.md#create-spec)部分创建的流水线规范。
- `OUTPUT_DIRECTORY`：用于存储输出制品的 Cloud Storage 存储桶的 URI。此路径是流水线的根输出目录，用于生成输出工件的路径。
- `NETWORK_ATTACHMENT_NAME`：要连接到 `PipelineJob` 资源的 Compute Engine 网络连接的名称。如需获取网络连接，您必须已完成[准备工作](../../index.md#before-you-begin)部分中的步骤。如需详细了解网络连接，请参阅[设置 VPC 网络、子网和网络连接](../general/vpc-psc-i-setup.md#set_up_a_network_subnet_and_network_attachment)。
- `DNS_DOMAIN`：您在设置专用 DNS 对等互连时创建的专用 Cloud DNS 区域的 DNS 名称。
- `TARGET_PROJECT`：托管 VPC 网络的项目。
- `TARGET_NETWORK`：VPC 网络名称。

### REST

如需创建流水线运行，请使用 [pipelineJobs.create](../../reference/rest/v1/projects.locations.pipelineJobs/create.md) 方法发送 `POST` 请求。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您要在其中创建流水线运行的项目的 ID。
- `LOCATION`：要在其中创建流水线运行的区域。
- `DISPLAY_NAME`：流水线作业的名称。显示名称的长度上限为 128 个 UTF-8 字符。
- `PIPELINE_SPEC`：您在[创建流水线规范](../../index.md#create-spec)部分创建的流水线规范。
- `OUTPUT_DIRECTORY`：用于存储输出制品的 Cloud Storage 存储桶的 URI。此路径是流水线的根输出目录，用于生成输出工件的路径。
- `NETWORK_ATTACHMENT_NAME`：要连接到 `PipelineJob` 资源的 Compute Engine 网络连接的名称。如需获取网络连接，您必须已完成[准备工作](../../index.md#before-you-begin)部分中的步骤。如需详细了解网络连接，请参阅[设置 VPC 网络、子网和网络连接](../general/vpc-psc-i-setup.md#set_up_a_network_subnet_and_network_attachment)。
- `DNS_DOMAIN`：您在设置专用 DNS 对等互连时创建的专用 Cloud DNS 区域的 DNS 名称。
- `TARGET_PROJECT`：托管 VPC 网络的项目。
- `TARGET_NETWORK`：VPC 网络名称。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs
```

请求 JSON 正文：

```
{
  "display_name": "DISPLAY_NAME",
  "pipeline_spec": "PIPELINE_SPEC",
  "runtime_config": {
       "gcs_output_directory": "OUTPUT_DIRECTORY",
   },
   "psc_interface_config": {
      "network_attachment": "NETWORK_ATTACHMENT_NAME",
      "dns_peering_configs": [
      {
        "domain": "DNS_DOMAIN",
        "target_project": "TARGET_PROJECT",
        "target_network": "TARGET_NETWORK"
      }
    ]
  }
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs" | Select-Object -Expand Content
```

您应该会看到类似如下所示的输出。`PIPELINE_JOB_ID` 表示流水线运行的 ID，`SERVICE_ACCOUNT_NAME` 表示用于运行流水线的服务账号。

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/pipelineJobs/PIPELINE_JOB_ID",
  "displayName": "DISPLAY_NAME",
  "createTime": "20xx-01-01T00:00:00.000000Z",
  "updateTime": "20xx-01-01T00:00:00.000000Z",
  "pipelineSpec": PIPELINE_SPEC,
  "state": "PIPELINE_STATE_PENDING",
  "labels": {
    "vertex-ai-pipelines-run-billing-id": "VERTEX_AI_PIPELINES_RUN_BILLING_ID"
  },
  "runtimeConfig": {
    "gcsOutputDirectory": "OUTPUT_DIRECTORY"
  },
  "serviceAccount": "SERVICE_ACCOUNT_NAME"
  "pscInterfaceConfig": {
    "networkAttachment": "NETWORK_ATTACHMENT_NAME",
    "dnsPeeringConfigs": [
      {
        "domain": "DNS_DOMAIN",
        "targetProject": "TARGET_PROJECT",
        "targetNetwork": "TARGET_NETWORK"
      }
    ]
  }
}
```
