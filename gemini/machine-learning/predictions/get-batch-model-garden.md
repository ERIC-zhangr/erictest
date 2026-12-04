---
title: "从自行部署的 Model Garden 模型获取批量预测结果"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-model-garden?hl=zh-cn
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

[Model Garden](../../models/model-garden/explore-models.md) 中提供的部分模型可在您自己的 Google Cloud 项目中自行部署，用于提供批量预测。借助批量预测，您可以高效地使用模型来处理对延迟时间不敏感的多个纯文本提示。

## 准备输入

在开始之前，请在 BigQuery 表中或以 Cloud Storage 中的 JSONL 文件形式准备输入内容。这两种来源的输入都必须遵循 [OpenAI API 架构](https://platform.openai.com/docs/api-reference/fine-tuning/chat-input) JSON 格式，如以下示例所示：

```json
{"body": {"messages": [{"role": "user", "content": "Give me a recipe for banana bread"}], "max_tokens": 1000}}
```

> **注意** ：Gemini Enterprise Agent Platform 不使用 `custom_id`、`method`、`url` 和 `model` 字段。您可以添加这些字段，但批量预测作业会忽略它们。

### BigQuery

BigQuery 输入表必须遵循以下架构：

| 列名 | 说明 |
| --- | --- |
| custom_id | 每个请求的 ID，用于将输入与输出进行匹配。 |
| 方法 | 请求方法。 |
| 网址 | 请求端点。 |
| body(JSON) | 您的输入提示。 |

- 输入表可以有其他列，这些列会被批量作业忽略，并直接传递到输出表。
- 批量预测作业为批量预测输出预留了两个列名：**response(JSON)** 和 **id**。请勿在输入表中使用这些列。
- 系统会舍弃 **method** 和 **url** 列，不会将其包含在输出表中。

### Cloud Storage

对于 Cloud Storage，输入文件必须是位于 Cloud Storage 存储桶中的 JSONL 文件。

## 获取模型所需的资源

选择模型并查询其资源要求。所需资源会显示在响应的 `dedicatedResources` 字段中，您可以在批量预测作业的配置中指定这些资源。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `PUBLISHER`：模型发布方，例如 `meta`、`google`、`mistral-ai` 或 `deepseek-ai`。
- `PUBLISHER_MODEL_ID`：模型的发布方模型 ID，例如 `llama3_1`。
- `VERSION_ID`：模型的发布方版本 ID，例如 `llama-3.1-8b-instruct`。

HTTP 方法和网址：

```
GET "https://us-central1-aiplatform.googleapis.com/ui/publishers/PUBLISHER/models/PUBLISHER_MODEL_ID@VERSION_ID" | jq '.supportedActions.multiDeployVertex'
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "x-goog-user-project: PROJECT_ID" \     ""https://us-central1-aiplatform.googleapis.com/ui/publishers/PUBLISHER/models/PUBLISHER_MODEL_ID@VERSION_ID" | jq '.supportedActions.multiDeployVertex'"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred"; "x-goog-user-project" = "PROJECT_ID" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri ""https://us-central1-aiplatform.googleapis.com/ui/publishers/PUBLISHER/models/PUBLISHER_MODEL_ID@VERSION_ID" | jq '.supportedActions.multiDeployVertex'" | Select-Object -Expand Content
```

您应该会收到一个成功的状态代码 (2xx) 和一个空响应。

## 请求批量预测

使用来自 BigQuery 或 Cloud Storage 的输入，对自行部署的 Model Garden 模型进行批量预测。您可以独立选择将预测结果输出到 BigQuery 表或 Cloud Storage 存储桶中的 JSONL 文件。

### BigQuery

指定 BigQuery 输入表、模型和输出位置。批量预测作业和您的表必须位于同一区域。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：支持 Model Garden 自行部署模型的区域。
- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
  。
- `MODEL`：要进行调优的[模型](../../index.md#models)的名称，例如 `llama-3.1-8b-instruct`。
- `PUBLISHER`：模型发布方，例如 `meta`、`google`、`mistral-ai` 或 `deepseek-ai`。
- `INPUT_URI`：批量预测输入所在的 BigQuery 表，例如 `myproject.mydataset.input_table`。
- `OUTPUT_FORMAT`：如需输出到 BigQuery 表，请指定 `bigquery`。如需输出到 Cloud Storage 存储桶，请指定 `jsonl`。
- `DESTINATION`：对于 BigQuery，请指定 `bigqueryDestination`。对于 Cloud Storage，请指定 `gcsDestination`。
- `OUTPUT_URI_FIELD_NAME`：对于 BigQuery，请指定 `outputUri`。对于 Cloud Storage，请指定 `outputUriPrefix`。
- `OUTPUT_URI`：对于 BigQuery，请指定表位置，例如 `myproject.mydataset.output_result`。对于 Cloud Storage，请指定存储桶和文件夹位置，例如 `gs://mybucket/path/to/outputfile`。
- `MACHINE_TYPE`：定义要为模型部署的资源集，例如 `g2-standard-4`。
- `ACC_TYPE`：指定要添加到批量预测作业中的加速器，以帮助在处理密集型工作负载时提高性能，例如 `NVIDIA_L4`。
- `ACC_COUNT`：要在批量预测作业中使用的加速器数量。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs
```

请求 JSON 正文：

```
'{
  "displayName": "JOB_NAME",
  "model": "publishers/PUBLISHER/models/MODEL",
  "inputConfig": {
    "instancesFormat":"bigquery",
    "bigquerySource":{
      "inputUri" : "INPUT_URI"
    }
  },
  "outputConfig": {
    "predictionsFormat":"OUTPUT_FORMAT",
    "DESTINATION":{
      "OUTPUT_URI_FIELD_NAME": "OUTPUT_URI"
    }
  },
  "dedicated_resources": {
    "machine_spec": {
      "machine_type": "MACHINE_TYPE",
      "accelerator_type": "ACC_TYPE",
      "accelerator_count": ACC_COUNT,
    },
    "starting_replica_count": 1,
  },
}'
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
{
"name":
  "projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/BATCH_JOB_ID",
  "displayName": "JOB_NAME",
  "model": "publishers/PUBLISHER/models/MODEL",
  "inputConfig": {
    "instancesFormat":"bigquery",
    "bigquerySource":{
      "inputUri" : "INPUT_URI"
    }
  },
  "outputConfig": {
    "predictionsFormat":"OUTPUT_FORMAT",
    "DESTINATION":{
      "OUTPUT_URI_FIELD_NAME": "OUTPUT_URI"
    }
  },
  "state": "JOB_STATE_PENDING",
  "createTime": "2024-10-16T19:33:59.153782Z",
  "updateTime": "2024-10-16T19:33:59.153782Z",
  "labels": {
    "purpose": "testing"
  },
  "modelVersionId": "1"
}
```

### Cloud Storage

指定 JSONL 文件的 Cloud Storage 位置、模型和输出位置。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `LOCATION`：支持 Model Garden 自行部署模型的区域。
- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
  。
- `MODEL`：要进行调优的[模型](../../index.md#models)的名称，例如 `llama-3.1-8b-instruct`。
- `PUBLISHER`：模型发布方，例如 `meta`、`google`、`mistral-ai` 或 `deepseek-ai`。
- `INPUT_URI`：JSONL 批量预测输入的 Cloud Storage 位置，例如 `gs://bucketname/path/to/jsonl`。
- `OUTPUT_FORMAT`：如需输出到 BigQuery 表，请指定 `bigquery`。如需输出到 Cloud Storage 存储桶，请指定 `jsonl`。
- `DESTINATION`：对于 BigQuery，请指定 `bigqueryDestination`。对于 Cloud Storage，请指定 `gcsDestination`。
- `OUTPUT_URI_FIELD_NAME`：对于 BigQuery，请指定 `outputUri`。对于 Cloud Storage，请指定 `outputUriPrefix`。
- `OUTPUT_URI`：对于 BigQuery，请指定表位置，例如 `myproject.mydataset.output_result`。对于 Cloud Storage，请指定存储桶和文件夹位置，例如 `gs://mybucket/path/to/outputfile`。
- `MACHINE_TYPE`：定义要为模型部署的资源集，例如 `g2-standard-4`。
- `ACC_TYPE`：指定要添加到批量预测作业中的加速器，以帮助在处理密集型工作负载时提高性能，例如 `NVIDIA_L4`。
- `ACC_COUNT`：要在批量预测作业中使用的加速器数量。

HTTP 方法和网址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs
```

请求 JSON 正文：

```
'{
  "displayName": "JOB_NAME",
  "model": "publishers/PUBLISHER/models/MODEL",
  "inputConfig": {
    "instancesFormat":"jsonl",
    "gcsDestination":{
      "uris" : "INPUT_URI"
    }
  },
  "outputConfig": {
    "predictionsFormat":"OUTPUT_FORMAT",
    "DESTINATION":{
      "OUTPUT_URI_FIELD_NAME": "OUTPUT_URI"
    }
  },
  "dedicated_resources": {
    "machine_spec": {
        "machine_type": "MACHINE_TYPE",
        "accelerator_type": "ACC_TYPE",
        "accelerator_count": ACC_COUNT,
    },
    "starting_replica_count": 1,
  },
}'
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
{
"name":
  "projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/BATCH_JOB_ID",
  "displayName": "JOB_NAME",
  "model": "publishers/PUBLISHER/models/MODEL",
  "inputConfig": {
    "instancesFormat": "jsonl",
    "gcsSource": {
      "uris": [
        "INPUT_URI"
      ]
    }
  },
  "outputConfig": {
    "predictionsFormat":"OUTPUT_FORMAT",
    "DESTINATION":{
      "OUTPUT_URI_FIELD_NAME": "OUTPUT_URI"
    }
  },
  "state": "JOB_STATE_PENDING",
  "createTime": "2024-10-16T19:33:59.153782Z",
  "updateTime": "2024-10-16T19:33:59.153782Z",
  "labels": {
    "purpose": "testing"
  },
  "modelVersionId": "1"
}
```

## 获取批量预测作业的状态

获取批量预测作业的状态，以检查其是否已成功完成。作业时长取决于您提交的输入项数量。

### REST

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
  。
- `LOCATION`：批量作业所在的区域。
- `JOB_ID`：您创建作业时返回的批量作业 ID。

HTTP 方法和网址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/JOB_ID
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/JOB_ID"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/JOB_ID" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
{
"name":
  "projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/BATCH_JOB_ID",
  "displayName": "JOB_NAME",
  "model": "publishers/PUBLISHER/models/MODEL",
  "inputConfig": {
    "instancesFormat":"bigquery",
    "bigquerySource":{
      "inputUri" : "INPUT_URI"
    }
  },
  "outputConfig": {
    "predictionsFormat":"OUTPUT_FORMAT",
    "DESTINATION":{
      "OUTPUT_URI_FIELD_NAME": "OUTPUT_URI"
    }
  },
  "state": "JOB_STATE_SUCCEEDED",
  "createTime": "2024-10-16T19:33:59.153782Z",
  "updateTime": "2024-10-16T19:33:59.153782Z",
  "labels": {
    "purpose": "testing"
  },
  "modelVersionId": "1"
}
```

## 检索输出

批量预测作业完成后，可从您指定的位置检索输出：

- 对于 BigQuery，输出位于目标 BigQuery 表的 **response(JSON)** 列中。
- 对于 Cloud Storage，输出会以 JSONL 文件的形式保存在输出 Cloud Storage 位置中。

## 支持的模型

Gemini Enterprise Agent Platform 支持对以下自行部署的模型进行批量预测：

- Llama

  - `publishers/meta/models/llama3_1@llama-3.1-8b-instruct`
  - `publishers/meta/models/llama3_1@llama-3.1-70b-instruct`
  - `publishers/meta/models/llama3_1@llama-3.1-405b-instruct-fp8`
  - `publishers/meta/models/llama3-2@llama-3.2-1b-instruct`
  - `publishers/meta/models/llama3-2@llama-3.2-3b-instruct`
  - `publishers/meta/models/llama3-2@llama-3.2-90b-vision-instruct`

- Gemma

  - `publishers/google/models/gemma@gemma-1.1-2b-it`
  - `publishers/google/models/gemma@gemma-7b-it`
  - `publishers/google/models/gemma@gemma-1.1-7b-it`
  - `publishers/google/models/gemma@gemma-2b-it`
  - `publishers/google/models/gemma2@gemma-2-2b-it`
  - `publishers/google/models/gemma2@gemma-2-9b-it`
  - `publishers/google/models/gemma2@gemma-2-27b-it`

- Mistral

  - `publishers/mistral-ai/models/mistral@mistral-7b-instruct-v0.2`
  - `publishers/mistral-ai/models/mistral@mistral-7b-instruct-v0.3`
  - `publishers/mistral-ai/models/mistral@mistral-7b-instruct-v0.1`
  - `publishers/mistral-ai/models/mistral@mistral-nemo-instruct-2407`

- Deepseek

  - `publishers/deepseek-ai/models/deepseek-r1@deepseek-r1-distill-llama-8b`
