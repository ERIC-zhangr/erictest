---
title: "记录和分享请求和回答"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/request-response-logging?hl=zh-cn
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

Gemini Enterprise Agent Platform 可以记录 Gemini 和受支持的合作伙伴模型的请求和回答样本。日志会保存到 BigQuery 表中，以供查看和分析。此外，Agent Platform 还可以与某些 MaaS 合作伙伴分享特定高级 AI 模型的请求-响应日志，以帮助您履行对这些 MaaS 合作伙伴的义务。

本页介绍了如何为基础模型和微调模型配置请求-响应日志。

> 如需查看请求-响应日志记录示例，请在以下任一环境中运行“使用 Gemini 进行请求和响应日志记录简介”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/logging/intro_request_response_logging.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Flogging%2Fintro_request_response_logging.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Flogging%2Fintro_request_response_logging.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/logging/intro_request_response_logging.ipynb)

## 日志记录支持的 API 方法

所有使用 [`generateContent`](../../reference/rest/v1/projects.locations.publishers.models/generateContent.md) 或 [`streamGenerateContent`](../../reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md) 的 Gemini 模型均支持请求-响应日志。

还支持以下使用 [`rawPredict`](../../reference/rest/v1/projects.locations.publishers.models/rawPredict.md) 或 [`streamRawPredict`](../../reference/rest/v1/projects.locations.publishers.models/streamRawPredict.md) 的合作伙伴模型：

- Anthropic Claude

## 基础模型的请求-响应日志

您可以使用 REST API 或 Python SDK 为基础模型配置请求-响应日志。日志记录配置可能需要几分钟才能生效。

### 启用请求-响应日志记录

根据需要选择以下任一标签页，了解如何为基础模型启用请求-响应日志。

对于 Anthropic 模型，仅支持通过 REST 配置日志记录。通过 REST API 启用日志记录配置，方法是将发布方设置为 `anthropic`，并将模型名称设置为[受支持的 Claude 模型](../partner-models/claude/use-claude.md)之一。

### Python SDK

此方法可用于创建或更新 `PublisherModelConfig`。

```python
# Specify the preview version of GenerativeModel
import vertexai
from vertexai.preview.generative_models import(
    GenerativeModel,
    )

PROJECT_ID = "PROJECT_ID"
LOCATION = "LOCATION"

vertexai.init(project=PROJECT_ID, location=LOCATION)

publisher_model = GenerativeModel("gemini-2.5-flash")

# Set logging configuration
publisher_model.set_request_response_logging_config(
    enabled=True,
    sampling_rate=1.0,
    bigquery_destination="bq://PROJECT_ID.DATASET_NAME.TABLE_NAME",
    enable_otel_logging=True
    )
```

### REST API

使用 `setPublisherModelConfig` 创建或更新 `PublisherModelConfig`：

在使用任何请求数据之前，请先进行以下替换：

- `ENDPOINT_PREFIX`：模型资源所在的区域，后跟 `-`。例如 `us-central1-`。如果使用全球端点，请留空。请求-响应日志记录功能适用于[模型支持的所有区域](../../resources/locations.md)。
- `PROJECT_ID`：您的项目 ID。
- `LOCATION`：模型资源所在的区域。
      如果使用全球端点，请输入 `global`。
- `PUBLISHER`：发布方名称。例如 `google`。
- `MODEL`：基础模型名称。例如 `gemini-2.0-flash-001`。
- `SAMPLING_RATE`：为了降低存储费用，您可以设置一个介于 0 和 1 之间的数字，用于定义要记录的请求的比例。例如，值为 1 会记录所有请求，值为 0.1 会记录 10% 的请求。
- `BQ_URI`：用于日志记录的 BigQuery 表的 URI。例如，`bq://PROJECT_ID.DATASET_NAME.TABLE_NAME`。如果您使用全球端点（`LOCATION` 设置为 `global`），则必须指定现有 BigQuery 数据集，例如 `bq://PROJECT_ID.DATASET_NAME` 或 `bq://PROJECT_ID.DATASET_NAME.TABLE_NAME`。如果您使用区域端点且仅指定项目 ID (`bq://PROJECT_ID`)，则系统会创建名为 `publishers_PUBLISHER_models_MODEL_ENDPOINT_ID` 的数据集，其中 `PUBLISHER` 和 `MODEL` 遵循 [BigQuery 命名规则](https://docs.cloud.google.com/bigquery/docs/datasets?hl=zh-cn#dataset-naming)。如果您未指定表名称，则系统会创建名为 `request_response_logging` 的表。

HTTP 方法和网址：

```
POST https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig
```

请求 JSON 正文：

```
{
  "publisherModelConfig": {
     "loggingConfig": {
       "enabled": true,
       "samplingRate": SAMPLING_RATE,
       "bigqueryDestination": {
         "outputUri": "bq://BQ_URI"
       },
       "enableOtelLogging": true
     }
   }
 }
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

#### 响应

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1beta1.SetPublisherModelConfigOperationMetadata",
    "genericMetadata": {
      "createTime": "2025-03-11T22:42:54.283184Z",
      "updateTime": "2025-03-11T22:42:54.283184Z"
    }
  }
}
```

### 获取日志记录配置

使用 REST API 获取基础模型的请求-响应日志记录配置。请求-响应日志记录默认处于停用状态，直到您使用 `setPublisherModelConfig` 配置 `PublisherModelConfig` 资源。

### REST API

使用 `fetchPublisherModelConfig` 获取请求-响应日志记录配置：

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的项目 ID。
- `LOCATION`：模型资源的位置。
- `PUBLISHER`：发布方名称。例如 `google`。
- `MODEL`：基础模型名称。例如 `gemini-2.0-flash-001`。

HTTP 方法和网址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:fetchPublisherModelConfig
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:fetchPublisherModelConfig"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:fetchPublisherModelConfig" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

#### 响应

```
{
  "loggingConfig": {
    "enabled": true,
    "samplingRate": 1,
    "bigqueryDestination": {
      "outputUri": "bq://output-uri"
    },
    "enableOtelLogging": true
  }
}
```

如果尚未为指定位置的模型配置请求-响应日志记录，则请求会返回 `404 NOT_FOUND` 错误。此错误表示不存在 `PublisherModelConfig` 资源，并且请求-响应日志记录处于默认停用状态。如果之前配置了请求-响应日志记录，然后将其停用，则响应会在 `loggingConfig` 字段中返回 `"enabled": false`。如果为模型配置了与 MaaS 合作伙伴共享请求-响应日志，则响应还包含 `dataSharingEnabledProvider` 字段（请参阅[与 MaaS 合作伙伴共享请求和响应](../../index.md#share-requests-responses-with-maas-partners)）。

### 停用日志记录

使用 REST API 或 Python SDK 为基础模型停用请求-响应日志记录。

### Python SDK

```python
# Specify the preview version of GenerativeModel
import vertexai
from vertexai.preview.generative_models import(
    GenerativeModel,
    )

PROJECT_ID = "PROJECT_ID"
LOCATION = "LOCATION"

vertexai.init(project=PROJECT_ID, location=LOCATION)

publisher_model = GenerativeModel("gemini-2.5-flash")

# Disable logging
publisher_model.set_request_response_logging_config(
    enabled=False,
    sampling_rate=1.0,
    bigquery_destination="bq://PROJECT_ID.DATASET_NAME.TABLE_NAME"
    )
```

### REST API

使用 `setPublisherModelConfig` 停用日志记录：

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的项目 ID。
- `LOCATION`：模型资源的位置。
- `PUBLISHER`：发布方名称。例如 `google`。
- `MODEL`：基础模型名称。例如 `gemini-2.0-flash-001`。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig
```

请求 JSON 正文：

```
{
  "publisherModelConfig": {
     "loggingConfig": {
       "enabled": false
     }
  }
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

#### 响应

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1beta1.SetPublisherModelConfigOperationMetadata",
    "genericMetadata": {
      "createTime": "2025-03-11T22:42:54.283184Z",
      "updateTime": "2025-03-11T22:42:54.283184Z"
    }
  }
}
```

## 经过微调的模型的请求-响应日志

您可以使用 REST API 或 Python SDK 为经过微调的模型配置请求-响应日志。

> **注意**：在预览版中，您必须使用 v1beta1 版本的 REST API 才能查看更新后的 BigQuery 日志记录架构。

### 启用请求-响应日志

根据需要选择以下任一标签页，了解如何为经过微调的模型启用请求-响应日志。

### Python SDK

此方法可用于更新端点的请求-响应日志记录配置。

```python
# Specify the preview version of GenerativeModel
import vertexai
from vertexai.preview.generative_models import(
    GenerativeModel,
    )

PROJECT_ID = "PROJECT_ID"
LOCATION = "LOCATION"

vertexai.init(project=PROJECT_ID, location=LOCATION)

tuned_model = GenerativeModel(f"projects/{PROJECT_ID}/locations/{LOCATION}/endpoints/ENDPOINT_ID")

# Set logging configuration
tuned_model.set_request_response_logging_config(
    enabled=True,
    sampling_rate=1.0,
    bigquery_destination=f"bq://{PROJECT_ID}.DATASET_NAME.TABLE_NAME",
    enable_otel_logging=True,
    )
```

### REST API

只有在使用 [`projects.locations.endpoints.create`](../../reference/rest/v1/projects.locations.endpoints/create.md) 创建端点或使用 [`projects.locations.endpoints.patch`](../../reference/rest/v1/projects.locations.endpoints/patch.md) 修补现有端点时才能启用请求-响应日志记录。

请求和响应会在端点级别记录，因此系统会记录发送到同一端点下所有已部署模型的请求。

[创建或修补端点](../../machine-learning/general/deployment.md#deploy_a_model_to_an_endpoint)时，请使用以下条目填充[端点资源](../../reference/rest/v1/projects.locations.endpoints.md)的 `predictRequestResponseLoggingConfig` 字段：

- `enabled`：设置为 `True` 以启用请求-响应日志记录。
- `samplingRate`：为降低存储费用，您可以设置一个介于 0 和 1 之间的数字，用于定义要记录的请求的比例。例如，值为 1 会记录所有请求，值为 0.1 会记录 10% 的请求。
- [`BigQueryDestination`](../../reference/rest/v1/BigQueryDestination.md)：用于日志记录的 BigQuery 表。如果仅指定项目 ID，则系统会创建名为 `ENDPOINT_DISPLAYNAMEENDPOINT_ID` 的数据集，其中 `ENDPOINT_DISPLAY_NAME` 遵循 [BigQuery 命名规则](https://cloud.google.com/bigquery/docs/datasets?hl=zh-cn#dataset-naming)。如果您未指定表名称，则系统会创建名为 `request_response_logging` 的表。
- `enableOtelLogging`：设置为 `true`，以在默认请求-响应日志记录的基础上启用 [OpenTelemetry (OTEL)](https://opentelemetry.io/docs/specs/otel/logs/) 日志记录。

如需查看 BigQuery 表架构，请参阅[日志记录表架构](../../index.md#schema)。

下面是一个示例配置：

```
{
  "predictRequestResponseLoggingConfig": {
    "enabled": true,
    "samplingRate": 0.5,
    "bigqueryDestination": {
      "outputUri": "bq://PROJECT_ID.DATASET_NAME.TABLE_NAME"
    },
    "enableOtelLogging": true
  }
}
```

### 获取日志记录配置

使用 REST API 获取经过微调的模型的请求-响应日志记录配置。

### REST API

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的项目 ID。
- `LOCATION`：端点资源的位置。
- `MODEL`：基础模型名称。例如 `gemini-2.0-flash-001`。
- `ENDPOINT_ID`：端点的 ID。

HTTP 方法和网址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

#### 响应

```
{
  "loggingConfig": {
    "enabled": true,
    "samplingRate": 1,
    "bigqueryDestination": {
      "outputUri": "bq://output-uri"
    },
    "enableOtelLogging": true
  }
}
```

### 停用日志记录配置

停用端点的请求-响应日志记录配置。

### Python SDK

```python
# Specify the preview version of GenerativeModel
import vertexai
from vertexai.preview.generative_models import(
    GenerativeModel,
    )

PROJECT_ID = "PROJECT_ID"
LOCATION = "LOCATION"

vertexai.init(project=PROJECT_ID, location=LOCATION)

tuned_model = GenerativeModel(f"projects/{PROJECT_ID}/locations/{LOCATION}/endpoints/ENDPOINT_ID")

# Disable logging
tuned_model.set_request_response_logging_config(
    enabled=False,
    sampling_rate=1.0,
    bigquery_destination="bq://PROJECT_ID.DATASET_NAME.TABLE_NAME"
    )
```

### REST API

```
{
"predictRequestResponseLoggingConfig": {
  "enabled": false
}
}
```

## 日志记录表架构

在 BigQuery 中，系统会使用以下架构记录日志：

| 字段名称 | 类型 | 备注 |
| --- | --- | --- |
| 端点 | STRING | 调优后模型部署到的端点的资源名称。 |
| deployed_model_id | STRING | 已部署到端点的调优模型的已部署模型 ID。 |
| logging_time | TIMESTAMP | 执行日志记录的时间。这大致是返回回答的时间。 |
| request_id | NUMERIC | 根据 API 请求自动生成的整数请求 ID。 |
| request_payload | STRING | 包含此字段是为了记录合作伙伴模型日志，以及与 Agent Platform 端点请求-响应日志向后兼容。 |
| response_payload | STRING | 包含此字段是为了记录合作伙伴模型日志，以及与 Agent Platform 端点请求-响应日志向后兼容。 |
| 模型 | STRING | 模型资源名称。 |
| model_version | STRING | 模型版本。对于 Gemini 模型，此值通常为“default”。 |
| api_method | STRING | generateContent、streamGenerateContent、rawPredict、streamRawPredict |
| full_request | JSON | 完整的 `GenerateContentRequest`。 |
| full_response | JSON | 完整的 `GenerateContentResponse`。 |
| metadata | JSON | 调用的任何元数据；包含请求延迟时间。 |
| otel_log | JSON | OpenTelemetry 架构格式的日志。仅在日志记录配置中启用了 `otel_logging` 时可用。 |

请注意，系统不会记录大于 BigQuery [Write API 10MB 行限制](https://docs.cloud.google.com/bigquery/quotas?hl=zh-cn#write-api-limits)的请求-响应对。

## 与 MaaS 合作伙伴共享请求和响应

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

对于某些高级 AI 模型，一些 MaaS 合作伙伴要求以防篡改的方式与其信任和安全团队共享提示和回答日志，以便他们监控潜在的滥用行为。例如，Anthropic Advanced AI 的使用受 Anthropic [服务专用条款](https://www.anthropic.com/legal/service-specific-terms) F 部分的约束。在 `dataSharingEnabledProvider` 功能处于启用状态时，系统会根据[高级 AI 安全附录](https://cloud.google.com/terms/advanced-ai-safety-addendum?hl=zh-cn)与 MaaS 合作伙伴实时共享记录的请求和回答。

如以下部分所述，您可以使用 [`setPublisherModelConfig` API](../../reference/rest/v1beta1/projects.locations.publishers.models/setPublisherModelConfig.md) 启用防盗请求-响应日志共享。

### 支持的模型

下表列出了支持共享请求和回答的 MaaS 合作伙伴和模型：

| 支持的 MaaS 合作伙伴 | 支持的模型 |
| --- | --- |
| Anthropic | - Claude Mythos 预览版 - Claude Mythos 5 - Google Cloud 上的 Anthropic Claude Fable 5 |

MaaS 合作伙伴和模型必须匹配。请求-响应日志只能与发布模型的 MaaS 合作伙伴共享。

### 前提条件

Google 必须先收到对此项目中《高级 AI 安全附录》的同意，然后才能启用数据共享。如需详细了解该附录，请参阅[高级 AI 安全](../abuse-monitoring.md#advanced-ai-safety)。

您无需为 BigQuery 启用请求-响应日志记录，即可使用请求-响应日志共享。

### 限制

默认情况下，受 VPC Service Controls 保护的项目无法与 MaaS 合作伙伴共享数据。不支持配置 VPC Service Controls 出站规则。如需为受 VPC Service Controls 保护的项目启用数据共享，请提交[支持请求](https://cloud.google.com/support-hub?e=13802955&hl=zh-cn)。

### 启用数据共享

如需为基础模型启用请求-响应日志共享，请使用 `setPublisherModelConfig` 将 `PublisherModelConfig` 资源的 `dataSharingEnabledProvider` 字段设置为模型发布方的大写名称（例如 `ANTHROPIC`）：

### REST API

在使用任何请求数据之前，请先进行以下替换：

- `ENDPOINT_PREFIX`：模型端点位置的适当前缀。请使用以下值：

  - 对于 `global` 端点，请使用 `aiplatform`。
  - 对于 `us` 或 `eu` 等多区域端点，请使用 `aiplatform.LOCATION.rep`。
  - 对于 `us-central1` 等区域端点，请使用 `LOCATION-aiplatform`。

- `PROJECT_ID`：您的项目 ID。
- `LOCATION`：模型端点的位置。例如 `global`、`us`、`eu` 或 `us-central1`。
- `PUBLISHER`：模型发布者的名称，采用小写形式。例如 `anthropic`。
- `MODEL`：基础模型名称。例如 `claude-fable-5`。
- `MAAS_PARTNER`：如需启用共享，请将此字段设置为模型发布者的名称（大写）。MaaS 合作伙伴必须是 `MODEL` 的 `PUBLISHER` 的大写版本。例如 `ANTHROPIC`。将此字段设置为 `MODEL_PROVIDER_UNSPECIFIED` 会停用数据共享。

HTTP 方法和网址：

```
POST https://ENDPOINT_PREFIX.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig
```

请求 JSON 正文：

```
{
  "publisherModelConfig": {
    "dataSharingEnabledProvider": "MAAS_PARTNER"
  }
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://ENDPOINT_PREFIX.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://ENDPOINT_PREFIX.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig" | Select-Object -Expand Content
```

您应该会收到一个成功的状态代码 (2xx) 和一个空响应。

### 获取共享配置

使用 `fetchPublisherModelConfig` 获取基础模型的数据共享配置。此 API 方法与[获取基础模型的日志记录配置](../../index.md#get-logging-configuration)所用的方法相同，会返回完整的 `PublisherModelConfig` 资源：

### REST API

在使用任何请求数据之前，请先进行以下替换：

- `ENDPOINT_PREFIX`：模型端点位置的适当前缀。请使用以下值：

  - 对于 `global` 端点，请使用 `aiplatform`。
  - 对于 `us` 或 `eu` 等多区域端点，请使用 `aiplatform.LOCATION.rep`。
  - 对于 `us-central1` 等区域端点，请使用 `LOCATION-aiplatform`。

- `PROJECT_ID`：您的项目 ID。
- `LOCATION`：模型端点的位置。例如 `global`、`us`、`eu` 或 `us-central1`。
- `PUBLISHER`：模型发布者的名称，采用小写形式。例如 `anthropic`。
- `MODEL`：基础模型名称。例如 `claude-fable-5`。

HTTP 方法和网址：

```
GET https://ENDPOINT_PREFIX.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:fetchPublisherModelConfig
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://ENDPOINT_PREFIX.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:fetchPublisherModelConfig"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://ENDPOINT_PREFIX.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:fetchPublisherModelConfig" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

```
{
  "loggingConfig": {},
  "dataSharingEnabledProvider": "ANTHROPIC"
}
```

响应包含以下字段：

- `loggingConfig`：BigQuery 的请求-响应日志记录配置。如果未配置请求-响应日志记录，则此对象为空 (`{}`)。如需详细了解 `loggingConfig` 中的字段，请参阅[启用请求-响应日志记录](../../index.md#enable-request-response-logging)和[获取日志记录配置](../../index.md#get-logging-configuration)。
- `dataSharingEnabledProvider`：已启用请求-响应日志共享的 MaaS 合作伙伴，例如 `ANTHROPIC`。如果数据共享功能处于停用状态，则此字段会设置为 `MODEL_PROVIDER_UNSPECIFIED` 或从响应中省略。

如果未针对指定位置的模型配置请求-响应日志记录或数据共享，则请求会返回 `404 NOT_FOUND` 错误，这表示不存在 `PublisherModelConfig` 资源，并且这两项设置都处于默认停用状态。

### 停用数据共享

如需为基础模型停用请求-响应日志共享，请使用 `setPublisherModelConfig` 将 `dataSharingEnabledProvider` 设置为 `MODEL_PROVIDER_UNSPECIFIED`（除模型发布商的大写名称之外的任何有效提供商值都会停用该模型的数据共享）：

### REST API

在使用任何请求数据之前，请先进行以下替换：

- `ENDPOINT_PREFIX`：模型端点位置的适当前缀。请使用以下值：

  - 对于 `global` 端点，请使用 `aiplatform`。
  - 对于 `us` 或 `eu` 等多区域端点，请使用 `aiplatform.LOCATION.rep`。
  - 对于 `us-central1` 等区域端点，请使用 `LOCATION-aiplatform`。

- `PROJECT_ID`：您的项目 ID。
- `LOCATION`：模型端点的位置。例如 `global`、`us`、`eu` 或 `us-central1`。
- `PUBLISHER`：模型发布者的名称，采用小写形式。例如 `anthropic`。
- `MODEL`：基础模型名称。例如 `claude-fable-5`。

HTTP 方法和网址：

```
POST https://ENDPOINT_PREFIX.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig
```

请求 JSON 正文：

```
{
  "publisherModelConfig": {
    "dataSharingEnabledProvider": "MODEL_PROVIDER_UNSPECIFIED"
  }
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://ENDPOINT_PREFIX.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://ENDPOINT_PREFIX.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig" | Select-Object -Expand Content
```

您应该会收到一个成功的状态代码 (2xx) 和一个空响应。

### 阻止数据共享请求

为防止与 MaaS 合作伙伴共享请求和响应日志，项目管理员可以执行以下任一操作：

- **强制执行 Organization Policy Service 自定义限制条件**：在 `aiplatform.googleapis.com/Endpoint` 上创建并强制执行 [Organization Policy Service 自定义限制条件](https://docs.cloud.google.com/organization-policy/create-custom-constraints?hl=zh-cn)，禁止为任何合作伙伴模型提供方设置 `dataSharingEnabledProvider`。如需了解详情，请参阅[强制执行自定义限制条件以防止数据共享](../../index.md#enforce-custom-constraint)。
- **创建 VPC Service Controls 边界**：创建 VPC Service Controls 服务边界，其中包含项目和作为受限服务的 `aiplatform.googleapis.com`。默认情况下，受 VPC Service Controls 保护的项目无法与合作伙伴模型共享数据。
- **禁止访问 Gemini Enterprise Agent Platform Model Garden 模型**：[禁止访问支持数据共享的 Model Garden 模型](../control-model-access.md)。
- **强制执行最小权限**：限制 `aiplatform.endpoints.setPublisherModelConfig` 权限，以防止未经授权的用户启用日志记录或日志共享。

#### 强制执行自定义限制条件以防止数据共享

如需创建并强制执行 Organization Policy Service 自定义限制条件，以防止与合作伙伴模型提供方共享请求和响应日志，请执行以下操作：

1. 创建一个名为 `prevent_data_sharing.yaml` 的自定义限制条件 YAML 文件，类似于以下示例。

   ```yaml
   name: organizations/ORGANIZATION_ID/customConstraints/custom.denyPartnerModelDataSharing
   resourceTypes:

   - aiplatform.googleapis.com/Endpoint
   methodTypes:

   - CREATE
   - UPDATE
   condition: "has(resource.publisherModelConfig.dataSharingEnabledProvider)"
   actionType: DENY
   displayName: Prevent partner model data sharing
   description: Prohibits enabling request and response log sharing with any partner model provider.
   ```

   将 `ORGANIZATION_ID` 替换为您的 Google Cloud 组织 ID。
2. 使用 `gcloud org-policies` 命令创建自定义限制条件：

   ```bash
   gcloud org-policies set-custom-constraint prevent_data_sharing.yaml
   ```
3. 通过创建名为 `enforce_policy.yaml` 的组织政策强制执行文件（类似于以下示例）来强制执行该政策：

   ```yaml
   name: organizations/ORGANIZATION_ID/policies/custom.denyPartnerModelDataSharing
   spec:
     rules:

     - enforce: true
   ```
4. 应用组织政策：

   ```bash
   gcloud org-policies set-policy enforce_policy.yaml
   ```

## 后续步骤

- [估算在线预测日志记录的价格](https://docs.cloud.google.com/stackdriver/estimating-bills?hl=zh-cn)。
- [使用 Google Cloud 控制台](../../machine-learning/predictions/deploy-model-console.md)或[使用 Agent Platform API](../../machine-learning/predictions/deploy-model-api.md) 部署模型。
- 了解[如何创建 BigQuery 表](https://docs.cloud.google.com/bigquery/docs/tables?hl=zh-cn)。
- 如需详细了解与请求响应日志记录相关的政策，请参阅以下内容：

  - 了解 [Responsible AI](../responsible-ai.md)
  - [滥用行为监控](../abuse-monitoring.md)
  - [零数据保留](../../resources/zero-data-retention.md)
