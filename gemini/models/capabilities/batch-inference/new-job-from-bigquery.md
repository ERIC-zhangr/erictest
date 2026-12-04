---
title: "适用于 BigQuery 的批量推理"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference/new-job-from-bigquery?hl=zh-cn
---

本页面介绍了如何使用 BigQuery 获取批量推理。

## 1. 准备输入

### BigQuery 存储空间输入

您的服务账号必须具有适当的 BigQuery 权限。如需向服务账号授予 **BigQuery User** 角色，请使用 [`gcloud iam service-accounts add-iam-policy-binding`](https://cloud.google.com/sdk/gcloud/reference/iam/service-accounts/add-iam-policy-binding?hl=zh-cn) 命令，如下所示：

```bash
    gcloud projects add-iam-policy-binding PROJECT_ID \
        --member="serviceAccount:SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com" \
        --role="roles/bigquery.user"
```

替换以下值：

- `PROJECT_ID`：在其中创建了您的服务账号的项目的 ID。
- `SERVICE_ACCOUNT_ID`：服务账号的 ID。

`request` 列是必需的，且必须是[有效的 JSON](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/data-types?hl=zh-cn#json_type)。此 JSON 数据表示您为模型提供的输入。

`request` 列中的内容必须与 [`GenerateContentRequest`](../../../reference/rest/v1/projects.locations.publishers.models/generateContent.md#request-body) 的结构匹配。

输入表的列数据类型可以是 `request` 以外的其他类型。这些列可以具有 [BigQuery 数据类型](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/data-types?hl=zh-cn)，但以下类型除外：数组、结构体、范围、日期时间和地理位置。这些列在内容生成中会被忽略，但会包含在输出表中。

> **重要提示：**请勿使用 `response` 或 `status` 作为列名称。这些关键字由系统预留，用于提供有关批量推理作业的信息。

| 示例输入 (JSON) |
| --- |
| ``` { "contents": [ { "role": "user", "parts": [ { "text": "Give me a recipe for banana bread." } ] } ], "system_instruction": { "parts": [ { "text": "You are a chef." } ] } } ``` |

## 2. 提交批量作业

您可以通过 Google Cloud 控制台、Google Gen AI SDK 或 REST API 创建批量作业。

作业和您的表必须位于同一区域。

> 如需查看使用批量推理的示例，请在以下其中一种环境中运行“使用 Gemini API 进行批量预测简介”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/batch-prediction/intro_batch_prediction.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fbatch-prediction%2Fintro_batch_prediction.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fbatch-prediction%2Fintro_batch_prediction.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/batch-prediction/intro_batch_prediction.ipynb)

### 控制台

1. 在 Google Cloud 控制台的“智能体平台”部分中，前往**批量推理**页面。

   [前往“批量推理”](https://console.cloud.google.com/agent-platform/batch-predictions?hl=zh-cn)
2. 点击**创建**。

### REST

如需创建批量推理作业，请使用 [`projects.locations.batchPredictionJobs.create`](../../../reference/rest/v1/projects.locations.batchPredictionJobs/create.md) 方法。

在使用任何请求数据之前，请先进行以下替换：

- `ENDPOINT_PREFIX`：模型资源所在的区域，后跟 `-`。例如 `us-central1-`。如果使用全球端点，请留空。**注意**：使用调优模型进行批量推理时，不支持使用全球端点。
- `LOCATION`：支持 Gemini 模型的区域。 如果使用全球端点，请输入 `global`。
- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `MODEL_PATH`：发布方模型名称，例如 `publishers/google/models/gemini-2.0-flash-001`；或调优后的端点名称，例如 `projects/PROJECT_ID/locations/LOCATION/models/MODEL_ID`，其中 `MODEL_ID` 是调优后的模型的模型 ID。
- `INPUT_URI`：批量推理输入所在的 BigQuery 表，例如 `bq://myproject.mydataset.input_table`。数据集必须与批量推理作业位于同一区域。不支持多区域数据集。
- `OUTPUT_FORMAT`：如需输出到 BigQuery 表，请指定 `bigquery`。如需输出到 Cloud Storage 存储桶，请指定 `jsonl`。
- `DESTINATION`：对于 BigQuery，请指定 `bigqueryDestination`。对于 Cloud Storage，请指定 `gcsDestination`。
- `OUTPUT_URI_FIELD_NAME`：对于 BigQuery，请指定 `outputUri`。对于 Cloud Storage，请指定 `outputUriPrefix`。
- `OUTPUT_URI`：对于 BigQuery，请指定表位置，例如 `bq://myproject.mydataset.output_result`。输出 BigQuery 数据集的区域必须与 Agent Platform 批量推理作业的区域相同。
      对于 Cloud Storage，请指定存储桶和目录位置，例如 `gs://mybucket/path/to/output`。

HTTP 方法和网址：

```
POST https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs
```

请求 JSON 正文：

```
{
  "displayName": "my-bigquery-batch-inference-job",
  "model": "MODEL_PATH",
  "inputConfig": {
    "instancesFormat": "bigquery",
    "bigquerySource":{
      "inputUri" : "INPUT_URI"
    }
  },
  "outputConfig": {
    "predictionsFormat": "OUTPUT_FORMAT",
    "DESTINATION": {
      "OUTPUT_URI_FIELD_NAME": "OUTPUT_URI"
    }
  }
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/BATCH_JOB_ID",
  "displayName": "my-bigquery-batch-inference-job",
  "model": "publishers/google/models/gemini-3.5-flash",
  "inputConfig": {
    "instancesFormat": "bigquery",
    "bigquerySource": {
      "inputUri" : "INPUT_URI"
    }
  },
  "outputConfig": {
    "predictionsFormat": "OUTPUT_FORMAT",
    "DESTINATION": {
      "OUTPUT_URI_FIELD_NAME": "OUTPUT_URI"
    }
  },
  "state": "JOB_STATE_PENDING",
  "createTime": "2024-10-16T19:33:59.153782Z",
  "updateTime": "2024-10-16T19:33:59.153782Z",
  "modelVersionId": "1"
}
```

响应包含批量作业的唯一标识符。
您可以使用 `BATCH_JOB_ID` 轮询批量作业的状态。如需了解详情，请参阅[监控作业状态](new-job-from-bigquery.md#monitor)。

注意：不支持自定义服务账号、实时进度、CMEK 和 VPCSC 报告。

### Python

#### 安装

```
pip install --upgrade google-genai
```

如需了解详情，请参阅 [SDK 参考文档](https://googleapis.github.io/python-genai/)。

设置环境变量以将 Google Gen AI SDK 与 Vertex AI 搭配使用：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

```python
import time

from google import genai
from google.genai.types import CreateBatchJobConfig, HttpOptions, JobState

client = genai.Client(http_options=HttpOptions(api_version="v1"))

# TODO(developer): Update and un-comment below line
# output_uri = f"bq://your-project.your_dataset.your_table"

job = client.batches.create(
    # To use a tuned model, set the model param to your tuned model using the following format:
    # model="projects/{PROJECT_ID}/locations/{LOCATION}/models/{MODEL_ID}
    model="gemini-3.8-flash",
    src="bq://storage-samples.generative_ai.batch_requests_for_multimodal_input",
    config=CreateBatchJobConfig(dest=output_uri),
)
print(f"Job name: {job.name}")
print(f"Job state: {job.state}")
# Example response:
# Job name: projects/.../locations/.../batchPredictionJobs/9876453210000000000
# Job state: JOB_STATE_PENDING

# See the documentation: https://googleapis.github.io/python-genai/genai.html#genai.types.BatchJob
completed_states = {
    JobState.JOB_STATE_SUCCEEDED,
    JobState.JOB_STATE_FAILED,
    JobState.JOB_STATE_CANCELLED,
    JobState.JOB_STATE_PAUSED,
}

while job.state not in completed_states:
    time.sleep(30)
    job = client.batches.get(name=job.name)
    print(f"Job state: {job.state}")
# Example response:
# Job state: JOB_STATE_PENDING
# Job state: JOB_STATE_RUNNING
# Job state: JOB_STATE_RUNNING
# ...
# Job state: JOB_STATE_SUCCEEDED
```

## 3. 监控作业状态和进度

提交作业后，您可以使用 API、SDK 和 Google Cloud 控制台检查批量作业的状态。

### 控制台

1. 前往**批量推理**页面。

   [前往“批量推理”](https://console.cloud.google.com/agent-platform/batch-predictions?hl=zh-cn)
2. 选择您的批量作业以监控进度。

### REST

如需监控批量推理作业，请使用 [`projects.locations.batchPredictionJobs.get`](../../../reference/rest/v1/projects.locations.batchPredictionJobs/get.md) 方法，并查看响应中的 [`CompletionStats`](../../../reference/rest/v1/projects.locations.batchPredictionJobs.md#CompletionStats) 字段。

在使用任何请求数据之前，请先进行以下替换：

- `ENDPOINT_PREFIX`：模型资源所在的区域，后跟 `-`。例如 `us-central1-`。
      如果使用全球端点，请留空。
- `LOCATION`：支持 Gemini 模型的区域。 如果使用全球端点，请输入 `global`。
- `PROJECT_ID`：您的项目 ID。
- `BATCH_JOB_ID`：您的批量作业 ID。

HTTP 方法和网址：

```
GET https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/BATCH_JOB_ID
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/BATCH_JOB_ID"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/BATCH_JOB_ID" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/BATCH_JOB_ID",
  "displayName": "my-cloud-storage-batch-prediction-job",
  "model": "publishers/google/models/gemini-3.5-flash",
  ...
  "state": "JOB_STATE_PENDING",
  "completionStats": {
    "successfulCount": "10",
    "failedCount": "1"
  },
  "createTime": "2024-10-16T19:33:59.153782Z",
  "updateTime": "2024-10-16T19:33:59.153782Z",
  "modelVersionId": "1"
}
```

### Python

#### 安装

```
pip install --upgrade google-genai
```

如需了解详情，请参阅 [SDK 参考文档](https://googleapis.github.io/python-genai/)。

设置环境变量以将 Google Gen AI SDK 与 Vertex AI 搭配使用：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

```python
    from google import genai
    from google.genai.types import HttpOptions

    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    # Get the batch job
# Eg. batch_job_name = "projects/123456789012/locations/.../batchPredictionJobs/1234567890123456789"
    batch_job = client.batches.get(name=batch_job_name)

    print(f"Job state: {batch_job.state}")
    # Example response:
    # Job state: JOB_STATE_PENDING
    # Job state: JOB_STATE_RUNNING
    # Job state: JOB_STATE_SUCCEEDED
```

给定批量作业的状态可以是以下任何一种：

- `JOB_STATE_PENDING`：容量的队列。作业在进入 `running` 状态之前，最多可以处于 `queue` 状态 72 小时。
- `JOB_STATE_RUNNING`：输入文件已成功验证，目前正在运行批量作业。
- `JOB_STATE_SUCCEEDED`：批量作业已完成，结果已准备就绪
- `JOB_STATE_FAILED`：输入文件未通过验证流程，或者无法在进入 `RUNNING` 状态后的 24 小时时间范围之内完成。
- `JOB_STATE_CANCELLING`：正在取消批量作业。
- `JOB_STATE_CANCELLED`：批处理作业已取消。

## 4. 检索批量输出

批量推理任务完成后，输出存储在您在请求中指定的 BigQuery 表中。

对于成功的行，模型回答会存储在 `response` 列中。
否则，错误详情会存储在 `status` 列中，以进一步检查。

### 输出示例

**成功示例**

```json
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "In a medium bowl, whisk together the flour, baking soda, baking powder."
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.14057204,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.14270912
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 8,
    "candidatesTokenCount": 396,
    "totalTokenCount": 404
  }
}
```

**失败示例**

- 请求

  ```json
  {"contents":[{"parts":{"text":"Explain how AI works in a few words."},"role":"tester"}]}
  ```
- 响应

  ```json
  Bad Request: {"error": {"code": 400, "message": "Please use a valid role: user, model.", "status": "INVALID_ARGUMENT"}}
  ```

## 继续创建未完成的批量作业

如果批量推理作业失败、被取消或过期，您可以通过创建新的批量作业来恢复该作业。新作业仅处理上一个作业中未完成或失败的请求，并将新结果与之前已完成请求的结果合并。例如，如果未完成的批量作业已完成 90%，则新作业会处理剩余 10% 的请求。

如需恢复批量作业，请创建一个新的批量作业，并将 [Cloud Storage 文件](new-job-from-cloud-storage.md)或 [BigQuery 表输出](new-job-from-bigquery.md)作为新作业的输入。

> **注意：**在极少数情况下，如果用户在恢复作业之前修改了作业的输出文件，系统会从修改后的输出文件恢复作业。系统不会验证输出文件是否已被修改。
