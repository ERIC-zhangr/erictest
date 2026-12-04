---
title: "使用监督式微调功能来调优 Gemini 模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use?hl=zh-cn
---

本文档介绍如何使用监督式微调来调优 Gemini 模型。

## 准备工作

在开始之前，您必须准备好监督式微调数据集。根据您的应用场景，准备数据集的要求会有所不同：

- [文本调优](../text.md)
- [图片调优](../image.md)
- [文档调优](../document.md)
- [音频调谐](../audio.md)
- [视频调优](../video.md)
- [调优函数调用](../function-calling.md)

> 如需查看使用 Google Gen AI SDK for Python 调优文本生成基础模型的示例，请在以下某个环境中运行“使用 Gemini 进行监督式微调以对文章进行总结”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/tuning/sft_gemini_summarization.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Ftuning%2Fsft_gemini_summarization.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Ftuning%2Fsft_gemini_summarization.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/tuning/sft_gemini_summarization.ipynb)

> 如需查看使用集成式 Gen AI Evaluation Service 进行监督式微调的示例，请在以下任一环境中运行“使用集成式 Gen AI Evaluation 进行监督式微调”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/tuning/sft_gemini_automatic_evaluation.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Ftuning%2Fsft_gemini_automatic_evaluation.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Ftuning%2Fsft_gemini_automatic_evaluation.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/tuning/sft_gemini_automatic_evaluation.ipynb)

## 支持的模型

以下 Gemini 模型支持监督式调优：

#### 点击即可展开支持的模型

- [Gemini 3.8 Flash](../../gemini/3-8-flash.md)
- [Gemini 3.5 Flash-Lite](../../gemini/3-5-flash-lite.md)
- [Gemini 3.5 Flash](../../gemini/3-5-flash.md)
- [Gemini 3.1 Flash-Lite](../../gemini/3-1-flash-lite.md)
- [Gemini 2.5 Pro](../../gemini/2-5-pro.md)
- [Gemini 2.5 Flash-Lite](../../gemini/2-5-flash-lite.md)
- [Gemini 2.5 Flash](../../gemini/2-5-flash.md)

## 创建调优作业

您可以使用 Google Cloud 控制台、Google Gen AI SDK、REST API 或 Colab Enterprise 创建监督式微调作业。

可选：（预览版）对于 Gemini 2.5 及更早的模型，添加 `evaluationConfig` 以在调优作业完成后使用 Gen AI Evaluation Service 自动[运行评估](../../run-evaluation.md)。此评估配置适用于 `us-central1` 区域。

### 控制台

> **注意：**只有 Gemini 2.5 及更早的模型支持使用控制台创建监督式微调作业。

如需使用Google Cloud 控制台通过监督式微调功能来调整文本模型，请执行以下步骤：

1. 在 Google Cloud 控制台的 Gemini Enterprise Agent Platform 部分中，前往 **Agent Studio** 页面。

   [前往 **Agent Studio**](https://console.cloud.google.com/agent-platform/generative/language/tuning?hl=zh-cn)
2. 点击**创建经调整的模型**。
3. 在**模型详情**下，配置以下内容：

  1. 在**已调优模型的名称**字段中，输入新的调优后模型的名称，最多 128 个字符。
  2. 在**基本模型**字段中，选择要调优的基础模型。
  3. 在**区域**下拉字段中，选择运行流水线调优作业以及部署调优后模型的区域。

4. 在**调优设置**下，配置以下内容：

  1. 在**周期数**字段中，输入要为模型调优运行的步数。
  2. 在**适配器大小**字段中，输入要用于模型调优的适配器大小。
  3. 在**学习速率调节系数**字段中，输入每次迭代时的步长。默认值为 1。
     。

5. 可选：如需停用中间检查点并仅使用最新检查点，请点击**仅导出最后一个检查点**切换开关。
6. 点击**继续**。

   **调优数据集**页面随即会打开。
7. 如需上传数据集文件，请选择以下选项之一：

  1. 如果您尚未上传数据集，请选中**将文件上传到 Cloud Storage** 单选按钮。

    1. 在**选择 JSONL 文件**字段中，点击**浏览**，然后选择数据集文件。
    2. 在**数据集位置**字段中，点击**浏览**并选择要存储数据集文件的 Cloud Storage 存储桶。

  2. 如果您的数据集文件已在 Cloud Storage 存储桶中，请选择 **Cloud Storage 上的现有文件**单选按钮。

    1. 在 **Cloud Storage 文件路径**字段中，点击**浏览**，然后选择数据集文件所在的 Cloud Storage 存储桶。

8. （可选）如需在训练期间获取验证指标，请点击**启用模型验证**切换开关。

  1. 在**验证数据集**文件中，输入验证数据集的 Cloud Storage 路径。

9. 点击**开始调优**。

   您的新模型会显示在**“调优和蒸馏”页面**上的**调优模型**部分下。模型调优完成后，**状态**会显示**成功**。

### Python

安装 Google Gen AI SDK：

```
pip install --upgrade google-genai
```

如需了解详情，请参阅相应的 [SDK 参考文档](https://googleapis.github.io/python-genai/)。

设置环境变量以将 Google Gen AI SDK 与 Gemini Enterprise Agent Platform 搭配使用：

```
# Replace PROJECT_ID with your project ID, and set GOOGLE_CLOUD_LOCATION to
# the region where the tuning job runs.
export GOOGLE_CLOUD_PROJECT=PROJECT_ID
export GOOGLE_CLOUD_LOCATION=us # Use us-central1 for Gemini 2.5 and earlier models
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

创建调优作业：

```python
import time

from google import genai
from google.genai.types import (
    CreateTuningJobConfig,
    EvaluationConfig,
    GcsDestination,
    HttpOptions,
    Metric,
    OutputConfig,
    TuningDataset,
    TuningValidationDataset,
)

# TODO(developer): Update and un-comment below line
# output_gcs_uri = "gs://your-bucket/your-prefix"

client = genai.Client(http_options=HttpOptions(api_version="v1beta1"))

training_dataset = TuningDataset(
    gcs_uri="gs://cloud-samples-data/ai-platform/generative_ai/gemini/text/sft_train_data.jsonl",
)
validation_dataset = TuningValidationDataset(
    gcs_uri="gs://cloud-samples-data/ai-platform/generative_ai/gemini/text/sft_validation_data.jsonl",
)

evaluation_config = EvaluationConfig(
    metrics=[
        Metric(name="FLUENCY", prompt_template="""Evaluate this {prediction}""")
    ],
    output_config=OutputConfig(
        gcs_destination=GcsDestination(
            output_uri_prefix=output_gcs_uri,
        )
    ),
)

tuning_job = client.tunings.tune(
    base_model="gemini-3.5-flash",
    training_dataset=training_dataset,
    config=CreateTuningJobConfig(
        tuned_model_display_name="Example tuning job",
        validation_dataset=validation_dataset,
        evaluation_config=evaluation_config,
    ),
)

running_states = set(
    [
        "JOB_STATE_PENDING",
        "JOB_STATE_RUNNING",
    ]
)

while tuning_job.state in running_states:
    print(tuning_job.state)
    tuning_job = client.tunings.get(name=tuning_job.name)
    time.sleep(60)

print(tuning_job.tuned_model.model)
print(tuning_job.tuned_model.endpoint)
print(tuning_job.experiment)
# Example response:
# projects/123456789012/locations/us-central1/models/1234567890@1
# projects/123456789012/locations/us-central1/endpoints/123456789012345
# projects/123456789012/locations/us-central1/metadataStores/default/contexts/tuning-experiment-2025010112345678

if tuning_job.tuned_model.checkpoints:
    for i, checkpoint in enumerate(tuning_job.tuned_model.checkpoints):
        print(f"Checkpoint {i + 1}: ", checkpoint)
    # Example response:
    # Checkpoint 1:  checkpoint_id='1' epoch=1 step=10 endpoint='projects/123456789012/locations/us-central1/endpoints/123456789000000'
    # Checkpoint 2:  checkpoint_id='2' epoch=2 step=20 endpoint='projects/123456789012/locations/us-central1/endpoints/123456789012345'
```

### REST

如需创建模型调优作业，请使用 [`tuningJobs.create`](../../../reference/rest/v1/projects.locations.tuningJobs/create.md) 方法发送 POST 请求。某些参数只受部分模型支持。确保仅包含您要调优的模型的适用参数。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `TUNING_JOB_REGION`：运行调优作业的[区域](../../../resources/locations.md)。这也是上传调优后模型的默认区域。对于 Gemini 3 及更高版本的模型，请使用 `us` 或 `eu` 多区域端点。
- `BASE_MODEL`：要调整的基础模型的名称。
- `TRAINING_DATASET_URI`：训练数据集的 Cloud Storage URI。数据集必须采用 JSONL 文件格式。为获得最佳效果，请提供至少 100 到 500 个样本。如需了解详情，请参阅[监督式调优数据集简介](prepare-data.md)。
- `VALIDATION_DATASET_URI` 可选：验证数据集文件的 Cloud Storage URI。
- `EPOCH_COUNT`可选：在训练期间，模型完整通过整个训练数据集的次数。如果不设置，则使用[预先填充的建议值](../../../reference/models/tuning.md#supervisedtuningspec)。
- `ADAPTER_SIZE`可选：用于调优作业的[适配器大小](../../../reference/models/tuning.md#adaptersize)。适配器大小会影响调优作业的可训练参数数量。适配器越大，意味着模型可以学习更复杂的任务，但需要更大的训练数据集和更长的训练时间。
- `LEARNING_RATE_MULTIPLIER` 可选：要应用于建议的学习速率的调节系数。如果不设置，则使用[建议的值](../../../reference/models/tuning.md#supervisedtuningspec)。
- `EXPORT_LAST_CHECKPOINT_ONLY`（可选）：设置为 `true` 可仅使用最新的检查点。
- `TUNED_MODEL_DISPLAYNAME`可选：调优后模型的显示名称。如果未设置，则会生成随机名称。
- `KMS_KEY_NAME`（可选）：用于保护资源的客户管理的加密密钥的 Cloud Key Management Service 资源标识符。密钥的格式为 `projects/my-project/locations/my-region/keyRings/my-kr/cryptoKeys/my-key`。密钥需要与计算资源创建位置处于同一区域。如需了解详情，请参阅[客户管理的加密密钥 (CMEK)](../../../machine-learning/general/cmek.md)。
- `SERVICE_ACCOUNT`（可选）：运行 tuningJob 工作负载所用的服务账号。如果未指定，则使用项目中的 Agent Platform Secure Fine-Tuning Service Agent。请参阅 [Tuning Service Agent](https://cloud.google.com/iam/docs/service-agents?hl=zh-cn#vertex-ai-secure-fine-tuning-service-account)。如果您计划使用客户管理的服务账号，则必须向该服务账号授予 `roles/aiplatform.tuningServiceAgent` 角色。此外，还要向客户管理的服务账号授予 [Tuning Service Agent](https://cloud.google.com/iam/docs/service-agents?hl=zh-cn#vertex-ai-secure-fine-tuning-service-account) `roles/iam.serviceAccountTokenCreator` 角色。

HTTP 方法和网址：

```
POST https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs
```

请求 JSON 正文：

```
{
  "baseModel": "BASE_MODEL",
  "supervisedTuningSpec" : {
      "trainingDatasetUri": "TRAINING_DATASET_URI",
      "validationDatasetUri": "VALIDATION_DATASET_URI",
      "hyperParameters": {
          "epochCount": EPOCH_COUNT,
          "adapterSize": "ADAPTER_SIZE",
          "learningRateMultiplier": LEARNING_RATE_MULTIPLIER
      },
      "exportLastCheckpointOnly": EXPORT_LAST_CHECKPOINT_ONLY
  },
  "tunedModelDisplayName": "TUNED_MODEL_DISPLAYNAME",
  "encryptionSpec": {
    "kmsKeyName": "KMS_KEY_NAME"
  },
  "serviceAccount": "SERVICE_ACCOUNT"
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
{
  "name": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID",
  "createTime": "CREATE_TIME",
  "updateTime": "UPDATE_TIME",
  "state": "STATE",
  "supervisedTuningSpec": {
        "trainingDatasetUri": "TRAINING_DATASET_URI",
        "validationDatasetUri": "VALIDATION_DATASET_URI",
        "hyperParameters": {
            "epochCount": EPOCH_COUNT,
            "adapterSize": "ADAPTER_SIZE",
            "learningRateMultiplier": LEARNING_RATE_MULTIPLIER
        }
    },
  "tunedModelDisplayName": "TUNED_MODEL_DISPLAYNAME",
  "encryptionSpec": {
    "kmsKeyName": "KMS_KEY_NAME"
  },
  "serviceAccount": "SERVICE_ACCOUNT"
}
```

#### 示例 curl 命令

```
PROJECT_ID=PROJECT_ID
LOCATION=us
curl \
-X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json; charset=utf-8" \
"https://aiplatform.${LOCATION}.rep.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/tuningJobs" \
-d \
$'{
   "baseModel": "gemini-3.5-flash",
   "supervisedTuningSpec" : {
      "trainingDatasetUri": "TRAINING_DATASET_URI",
      "validationDatasetUri": "VALIDATION_DATASET_URI"
   },
   "tunedModelDisplayName": "tuned_gemini"
}'
```

### REST

如需创建模型调优作业，请使用 [`tuningJobs.create`](../../../reference/rest/v1/projects.locations.tuningJobs/create.md) 方法发送 POST 请求。某些参数只受部分模型支持。确保仅包含您要调优的模型的适用参数。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `TUNING_JOB_REGION`：运行调优作业的[区域](../../../resources/locations.md)。这也是上传调优后模型的默认区域。Gemini 2.5 及更早版本的模型不支持多区域端点。使用区域级端点，例如 `us-central1`。
- `BASE_MODEL`：要调整的基础模型的名称。
- `TRAINING_DATASET_URI`：训练数据集的 Cloud Storage URI。数据集必须采用 JSONL 文件格式。为获得最佳效果，请提供至少 100 到 500 个样本。如需了解详情，请参阅[监督式调优数据集简介](prepare-data.md)。
- `VALIDATION_DATASET_URI` 可选：验证数据集文件的 Cloud Storage URI。
- `EPOCH_COUNT`可选：在训练期间，模型完整通过整个训练数据集的次数。如果不设置，则使用[预先填充的建议值](../../../reference/models/tuning.md#supervisedtuningspec)。
- `ADAPTER_SIZE`可选：用于调优作业的[适配器大小](../../../reference/models/tuning.md#adaptersize)。适配器大小会影响调优作业的可训练参数数量。适配器越大，意味着模型可以学习更复杂的任务，但需要更大的训练数据集和更长的训练时间。
- `LEARNING_RATE_MULTIPLIER` 可选：要应用于建议的学习速率的调节系数。如果不设置，则使用[建议的值](../../../reference/models/tuning.md#supervisedtuningspec)。
- `EXPORT_LAST_CHECKPOINT_ONLY`（可选）：设置为 `true` 可仅使用最新的检查点。
- `METRIC_SPEC`（可选）：您用于通过 Gen AI Evaluation Service 运行评估的一个或多个[指标规范](../../../reference/models/evaluation.md)。您可以使用以下指标规范：`pointwiseMetricSpec`、`pairwiseMetricSpec`、`exactMatchSpec`、`bleuSpec` 和 `rougeSpec`。
- `METRIC_SPEC_FIELD_NAME`（可选）：所选指标规范的必填字段。例如，`metricPromptTemplate`
- `METRIC_SPEC_FIELD_CONTENT`（可选）：所选指标规范的字段内容。例如，您可以将以下字段内容用于逐点评估：`"Evaluate the fluency of this sentence: {response}. Give score from 0 to       1. 0 - not fluent at all. 1 - very fluent."`
- `CLOUD_STORAGE_BUCKET`（可选）：用于存储 Gen AI Evaluation Service 所运行评估的结果的 Cloud Storage 存储桶。
- `TUNED_MODEL_DISPLAYNAME`可选：调优后模型的显示名称。如果未设置，则会生成随机名称。
- `KMS_KEY_NAME`（可选）：用于保护资源的客户管理的加密密钥的 Cloud Key Management Service 资源标识符。密钥的格式为 `projects/my-project/locations/my-region/keyRings/my-kr/cryptoKeys/my-key`。密钥需要与计算资源创建位置处于同一区域。如需了解详情，请参阅[客户管理的加密密钥 (CMEK)](../../../machine-learning/general/cmek.md)。
- `SERVICE_ACCOUNT`（可选）：运行 tuningJob 工作负载所用的服务账号。如果未指定，则使用项目中的 Agent Platform Secure Fine-Tuning Service Agent。请参阅 [Tuning Service Agent](https://cloud.google.com/iam/docs/service-agents?hl=zh-cn#vertex-ai-secure-fine-tuning-service-account)。如果您计划使用客户管理的服务账号，则必须向该服务账号授予 `roles/aiplatform.tuningServiceAgent` 角色。此外，还要向客户管理的服务账号授予 [Tuning Service Agent](https://cloud.google.com/iam/docs/service-agents?hl=zh-cn#vertex-ai-secure-fine-tuning-service-account) `roles/iam.serviceAccountTokenCreator` 角色。

HTTP 方法和网址：

```
POST https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs
```

请求 JSON 正文：

```
{
  "baseModel": "BASE_MODEL",
  "supervisedTuningSpec" : {
      "trainingDatasetUri": "TRAINING_DATASET_URI",
      "validationDatasetUri": "VALIDATION_DATASET_URI",
      "hyperParameters": {
          "epochCount": EPOCH_COUNT,
          "adapterSize": "ADAPTER_SIZE",
          "learningRateMultiplier": LEARNING_RATE_MULTIPLIER
      },
      "exportLastCheckpointOnly": EXPORT_LAST_CHECKPOINT_ONLY,
      "evaluationConfig": {
          "metrics": [
              {
                  "aggregationMetrics": ["AVERAGE", "STANDARD_DEVIATION"],
                  "METRIC_SPEC": {
                      "METRIC_SPEC_FIELD_NAME":
                          METRIC_SPEC_FIELD_CONTENT
                  }
              }
          ],
          "outputConfig": {
              "gcsDestination": {
                  "outputUriPrefix": "CLOUD_STORAGE_BUCKET"
              }
          }
      }
  },
  "tunedModelDisplayName": "TUNED_MODEL_DISPLAYNAME",
  "encryptionSpec": {
    "kmsKeyName": "KMS_KEY_NAME"
  },
  "serviceAccount": "SERVICE_ACCOUNT"
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
{
  "name": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID",
  "createTime": "CREATE_TIME",
  "updateTime": "UPDATE_TIME",
  "state": "STATE",
  "supervisedTuningSpec": {
        "trainingDatasetUri": "TRAINING_DATASET_URI",
        "validationDatasetUri": "VALIDATION_DATASET_URI",
        "hyperParameters": {
            "epochCount": EPOCH_COUNT,
            "adapterSize": "ADAPTER_SIZE",
            "learningRateMultiplier": LEARNING_RATE_MULTIPLIER
        }
    },
  "tunedModelDisplayName": "TUNED_MODEL_DISPLAYNAME",
  "encryptionSpec": {
    "kmsKeyName": "KMS_KEY_NAME"
  },
  "serviceAccount": "SERVICE_ACCOUNT"
}
```

#### 示例 curl 命令

```
PROJECT_ID=PROJECT_ID
LOCATION=us-central1
curl \
-X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json; charset=utf-8" \
"https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/tuningJobs" \
-d \
$'{
   "baseModel": "gemini-2.5-flash",
   "supervisedTuningSpec" : {
      "trainingDatasetUri": "TRAINING_DATASET_URI",
      "validationDatasetUri": "VALIDATION_DATASET_URI"
   },
   "tunedModelDisplayName": "tuned_gemini"
}'
```

### Colab Enterprise

您可以使用 Colab Enterprise 中的侧边栏在 Agent Platform 中创建模型调优作业。侧边栏会将相关代码段添加到您的笔记本中。然后，您需要修改代码段并运行它们，以创建调优作业。如需详细了解如何将侧边栏与 Agent Platform 调优作业搭配使用，请参阅[与 Agent Platform 交互以调优模型](https://docs.cloud.google.com/colab/docs/tuning?hl=zh-cn)。

1. 在 Google Cloud 控制台中，前往 Colab Enterprise **我的笔记本**页面。

   [前往我的笔记本](https://console.cloud.google.com/colab/notebooks?hl=zh-cn)
2. 在**区域**菜单中，选择包含笔记本的区域。
3. 点击您要打开的笔记本。如果您尚未创建笔记本，请[创建一个笔记本](https://docs.cloud.google.com/colab/docs/create-console-quickstart?hl=zh-cn#create)。
4. 在侧边栏中，点击笔记本右侧的

   ![](https://docs.cloud.google.com/static/colab/images/icon-tuning.png?hl=zh-cn)

    **调优**按钮。

   侧边栏会展开**调优**标签页。
5. 点击**调优 Gemini 模型**按钮。

   Colab Enterprise 会在您的笔记本中添加代码单元，以便您调优 Gemini 模型。
6. 在笔记本中，找到存储参数值的代码单元。
    您将使用这些参数与 Agent Platform 进行交互。
7. 更新以下参数的值：

  - `PROJECT_ID`：笔记本所在项目的 ID。
  - `REGION`：笔记本所在的区域。
  - `TUNED_MODEL_DISPLAY_NAME`：经过调优的模型的名称。

8. 在下一个代码单元中，更新模型调优参数：

  - `source_model`：您要使用的 Gemini 模型，例如 `gemini-2.0-flash-001`。
  - `train_dataset`：训练数据集的网址。
  - `validation_dataset`：验证数据集的网址。
  - 根据需要调整其余参数。

9. 运行侧边栏添加到笔记本中的代码单元。
10. 最后一个代码单元运行完毕后，点击显示的

    ![](https://docs.cloud.google.com/static/colab/images/icon-tuning.png?hl=zh-cn)

     **View tuning job**（查看调优作业）按钮。
11. 侧边栏会显示有关模型调优作业的信息。

  - 当指标准备就绪后，**监控**标签页会显示调优指标。
  - **数据集**标签页会在数据集处理完毕后显示有关数据集的摘要和指标。
  - **详细信息**标签页显示有关调优作业的相关信息，例如调优方法和您使用的基准模型（源模型）。

12. 调优作业完成后，您可以直接从**调优详情**标签页转到可测试模型的页面。点击**测试**。

    Google Cloud 控制台会打开 Agent Platform **Text chat**（文字聊天）页面，您可以在其中测试模型。

### 调整超参数

建议您提交第一个调优作业，而无需更改超参数。默认值是基于基准测试结果的建议值，可实现最佳模型输出质量。

- 周期数：在训练期间，模型完整通过整个训练数据集的次数。Gemini Enterprise Agent Platform 会根据训练数据集大小自动调整默认值。此值基于基准测试结果，可优化模型输出质量。
- 适配器大小：用于调优作业的适配器大小。适配器大小会影响调优作业的可训练参数数量。适配器越大，意味着模型可以学习更复杂的任务，但需要更大的训练数据集和更长的训练时间。
- 学习速率调节系数：要应用于建议的学习速率的调节系数。您可以增加该值以加快收敛速度，也可以减小该值以避免过拟合。

如需了解有关监督式微调的最佳实践，请参阅博文[适用于 Gemini 的监督式微调：最佳实践指南](https://cloud.google.com/blog/products/ai-machine-learning/master-gemini-sft?hl=zh-cn)。

## 查看调优作业列表

您可以使用Google Cloud 控制台、Google Gen AI SDK 或使用 [`tuningJobs.list`](../../../reference/rest/v1/projects.locations.tuningJobs/list.md) 方法发送 GET 请求来查看当前项目中的调优作业列表。

### 控制台

> **注意：**只有 Gemini 2.5 及更早的模型支持使用控制台查看监督式微调作业。

如需在 Google Cloud 控制台中查看调优作业，请前往 **Agent Studio** 页面。

[前往 Agent Studio](https://console.cloud.google.com/agent-platform/generative/language/tuning?hl=zh-cn)

Gemini 调优作业列在**调优模型**部分下的表格中。

### Python

```python
from google import genai
from google.genai.types import HttpOptions

client = genai.Client(http_options=HttpOptions(api_version="v1"))

responses = client.tunings.list()
for response in responses:
    print(response.name)
    # Example response:
    # projects/123456789012/locations/us-central1/tuningJobs/123456789012345
```

### REST

如需查看模型调优作业列表，请使用 [`tuningJobs.list`](../../../reference/rest/v1/projects.locations.tuningJobs/list.md) 方法发送 GET 请求。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `TUNING_JOB_REGION`：运行调优作业的[区域](../../../resources/locations.md)。这也是上传调优后模型的默认区域。

HTTP 方法和网址：

```
GET https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
{
  "tuningJobs": [
    TUNING_JOB_1, TUNING_JOB_2, ...
  ]
}
```

### REST

如需查看模型调优作业列表，请使用 [`tuningJobs.list`](../../../reference/rest/v1/projects.locations.tuningJobs/list.md) 方法发送 GET 请求。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `TUNING_JOB_REGION`：运行调优作业的[区域](../../../resources/locations.md)。这也是上传调优后模型的默认区域。

HTTP 方法和网址：

```
GET https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
{
  "tuningJobs": [
    TUNING_JOB_1, TUNING_JOB_2, ...
  ]
}
```

## 获取调优作业的详细信息

如需获取当前项目中调优作业的详细信息，您可以使用Google Cloud 控制台、Google Gen AI SDK 或使用 [`tuningJobs.get`](../../../reference/rest/v1/projects.locations.tuningJobs/get.md) 方法发送 GET 请求。

### 控制台

> **注意：**只有 Gemini 2.5 及更早的模型支持使用控制台查看监督式微调作业的详细信息。

1. 如需在 Google Cloud 控制台中查看调优作业，请前往 **Agent Studio** 页面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/generative/language/tuning?hl=zh-cn)
2. 在**调优的模型**表中，找到您的模型，然后点击**详细信息**。

   系统会显示模型的详细信息。

### Python

```python
from google import genai
from google.genai.types import HttpOptions

client = genai.Client(http_options=HttpOptions(api_version="v1"))

# Get the tuning job and the tuned model.
# Eg. tuning_job_name = "projects/123456789012/locations/us-central1/tuningJobs/123456789012345"
tuning_job = client.tunings.get(name=tuning_job_name)

print(tuning_job.tuned_model.model)
print(tuning_job.tuned_model.endpoint)
print(tuning_job.experiment)
# Example response:
# projects/123456789012/locations/us-central1/models/1234567890@1
# projects/123456789012/locations/us-central1/endpoints/123456789012345
# projects/123456789012/locations/us-central1/metadataStores/default/contexts/tuning-experiment-2025010112345678
```

### REST

如需查看模型调优作业的详细信息，请使用 [`tuningJobs.get`](../../../reference/rest/v1/projects.locations.tuningJobs/get.md) 方法发送 GET 请求并指定 `TUNING_JOB_ID`。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `TUNING_JOB_REGION`：运行调优作业的[区域](../../../resources/locations.md)。这也是上传调优后模型的默认区域。
- `TUNING_JOB_ID`：调优作业的 ID。

HTTP 方法和网址：

```
GET https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
{
  "name": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID",
  "tunedModelDisplayName": "TUNED_MODEL_DISPLAYNAME",
  "createTime": "CREATE_TIME",
  "endTime": "END_TIME",
  "tunedModel": {
      "model": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/models/MODEL_ID",
      "endpoint": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/endpoints/ENDPOINT_ID"
  },
  "experiment": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/metadataStores/default/contexts/EXPERIMENT_ID",
  "tuningDataStats": {
      "supervisedTuningDataStats": {
          "tuningDatasetExampleCount": "TUNING_DATASET_EXAMPLE_COUNT",
          "totalBillableTokenCount": "TOTAL_BILLABLE_TOKEN_COUNT",
          "tuningStepCount": "TUNING_STEP_COUNT"
      }
  },
  "state": "STATE",
  "supervisedTuningSpec" : {
        "trainingDatasetUri": "TRAINING_DATASET_URI",
        "validationDatasetUri": "VALIDATION_DATASET_URI",
        "hyperParameters": {
            "epochCount": EPOCH_COUNT,
            "learningRateMultiplier": LEARNING_RATE_MULTIPLIER
        }
    }
}
```

### REST

如需查看模型调优作业的详细信息，请使用 [`tuningJobs.get`](../../../reference/rest/v1/projects.locations.tuningJobs/get.md) 方法发送 GET 请求并指定 `TUNING_JOB_ID`。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `TUNING_JOB_REGION`：运行调优作业的[区域](../../../resources/locations.md)。这也是上传调优后模型的默认区域。
- `TUNING_JOB_ID`：调优作业的 ID。

HTTP 方法和网址：

```
GET https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X GET \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method GET `    -Headers $headers `    -Uri "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
{
  "name": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID",
  "tunedModelDisplayName": "TUNED_MODEL_DISPLAYNAME",
  "createTime": "CREATE_TIME",
  "endTime": "END_TIME",
  "tunedModel": {
      "model": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/models/MODEL_ID",
      "endpoint": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/endpoints/ENDPOINT_ID"
  },
  "experiment": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/metadataStores/default/contexts/EXPERIMENT_ID",
  "tuningDataStats": {
      "supervisedTuningDataStats": {
          "tuningDatasetExampleCount": "TUNING_DATASET_EXAMPLE_COUNT",
          "totalBillableTokenCount": "TOTAL_BILLABLE_TOKEN_COUNT",
          "tuningStepCount": "TUNING_STEP_COUNT"
      }
  },
  "state": "STATE",
  "supervisedTuningSpec" : {
        "trainingDatasetUri": "TRAINING_DATASET_URI",
        "validationDatasetUri": "VALIDATION_DATASET_URI",
        "hyperParameters": {
            "epochCount": EPOCH_COUNT,
            "learningRateMultiplier": LEARNING_RATE_MULTIPLIER
        }
    }
}
```

## 取消调优作业

您可以使用 Google Cloud 控制台、Google Gen AI SDK 或使用 [`tuningJobs.cancel`](../../../reference/rest/v1/projects.locations.tuningJobs/cancel.md) 方法发送 POST 请求来取消当前项目中的调优作业。

### 控制台

> **注意：**只有 Gemini 2.5 及更早的模型支持使用控制台取消监督式微调作业。

1. 如需在 Google Cloud 控制台中取消调优作业，请前往 **Agent Studio** 页面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/generative/language/tuning?hl=zh-cn)
2. 在**调优的模型**表中，点击 more_vert **管理运行**。
3. 点击**取消**。

### Python

```python
from google import genai
from google.genai.types import HttpOptions

def cancel_tuning_job(tuning_job_name: str) -> None:
    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    # Cancel the tuning job.
    # Eg. tuning_job_name = "projects/123456789012/locations/us-central1/tuningJobs/123456789012345"
    client.tunings.cancel(name=tuning_job_name)
```

### REST

如需取消模型调优作业，请使用 [`tuningJobs.cancel`](../../../reference/rest/v1/projects.locations.tuningJobs/cancel.md) 方法发送 POST 请求并指定 `TUNING_JOB_ID`。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `TUNING_JOB_REGION`：运行调优作业的[区域](../../../resources/locations.md)。这也是上传调优后模型的默认区域。
- `TUNING_JOB_ID`：调优作业的 ID。

HTTP 方法和网址：

```
POST https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID:cancel
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d "" \     "https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID:cancel"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -Uri "https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID:cancel" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
{}
```

### REST

如需取消模型调优作业，请使用 [`tuningJobs.cancel`](../../../reference/rest/v1/projects.locations.tuningJobs/cancel.md) 方法发送 POST 请求并指定 `TUNING_JOB_ID`。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `TUNING_JOB_REGION`：运行调优作业的[区域](../../../resources/locations.md)。这也是上传调优后模型的默认区域。
- `TUNING_JOB_ID`：调优作业的 ID。

HTTP 方法和网址：

```
POST https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID:cancel
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d "" \     "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID:cancel"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -Uri "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID:cancel" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
{}
```

> **注意：**如果您已将 Gen AI Evaluation Service 配置为在调优期间自动运行，那么即使您取消调优作业，任何正在进行的评估仍会运行到完成。

## 评估调优后的模型

如果您未[配置 Gen AI Evaluation Service](../../../index.md#create_a_text_model_supervised_tuning_job) 以在调优作业完成后自动运行，则可以使用 Google Gen AI SDK，或者通过使用 `generateContent` 方法发送 POST 请求，来与经过调优的模型端点进行交互，就像与基础 Gemini 进行交互一样。

> **注意：**对于全球端点服务，REST 网址应使用 `aiplatform.googleapis.com`，而不是 `.rep.googleapis.com` 多区域端点。
>   请使用以下端点格式：
>
>
> ```
> https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/ENDPOINT_ID:generateContent
> ```

对于思考模型，请在调优任务中将思考预算设置为 `0`（对于 Gemini 2.5 及更早的模型）、将思考级别设置为 `LOW`（对于 Gemini 3.8 Flash），或将思考级别设置为 `MINIMAL`（对于其他 Gemini 3 模型），以提高性能并降低成本。在监督式微调期间，模型会适应调优数据集中的标准答案，并省略思考过程。因此，调优后的模型只需很少的思考预算或无需思考预算即可有效处理任务。

以下示例向模型提示“为什么天空是蓝色的？”这一问题。

### 控制台

> **注意：**只有 Gemini 2.5 及更早的模型支持使用控制台测试调优后的模型。

1. 如需在 Google Cloud 控制台中查看调优后模型的详细信息，请前往 **Agent Studio** 页面。

   [前往 **Agent Studio**](https://console.cloud.google.com/agent-platform/generative/language/tuning?hl=zh-cn)
2. 在**调优的模型**表中，选择**测试**。

   系统会显示一个页面，您可以在其中创建与调优后模型进行的对话。

### Python

```python
from google import genai
from google.genai.types import HttpOptions

client = genai.Client(http_options=HttpOptions(api_version="v1"))

# Get the tuning job and the tuned model.
# Eg. tuning_job_name = "projects/123456789012/locations/us-central1/tuningJobs/123456789012345"
tuning_job = client.tunings.get(name=tuning_job_name)

contents = "Why is the sky blue?"

# Predicts with the tuned endpoint.
response = client.models.generate_content(
    model=tuning_job.tuned_model.endpoint,
    contents=contents,
)
print(response.text)
# Example response:
# The sky is blue because ...
```

### REST

如需使用提示测试调优的模型，请发送 POST 请求并指定 `MREP_LOCATION` 和 `ENDPOINT_ID`。
 对于全球端点服务，请使用上述备注中介绍的 `aiplatform.googleapis.com` 端点格式。

在使用任何请求数据之前，请先进行以下替换：

- `MREP_LOCATION`：运行调优作业的 Google Cloud多区域端点位置。
- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `ENDPOINT_ID`：来自 GET API 的调优的模型端点 ID。
- `TEMPERATURE`：温度 (temperature) 在生成回答期间用于采样，在应用 `topP` 和 `topK` 时会生成回答。温度可以控制词元选择的随机性。
  较低的温度有利于需要更少开放性或创造性回复的提示，而较高的温度可以带来更具多样性或创造性的结果。温度为 `0` 表示始终选择概率最高的词元。在这种情况下，给定提示的回复大多是确定的，但可能仍然有少量变化。

  如果模型返回的回答过于笼统、过于简短，或者模型给出后备回答，请尝试提高温度。 如果模型进入无限生成状态，将温度提高到至少 `0.1` 可能会改善结果。

   `1.0` 是建议的温度初始值。
- `TOP_P`：Top-P 可更改模型选择输出词元的方式。系统会按照概率从最高到最低的顺序选择 token，直到所选 token 的概率总和等于 top-P 值。例如，如果词元 A、B 和 C 的概率分别为 0.3、0.2 和 0.1，并且 top-P 值为 `0.5`，则模型将选择 A 或 B 作为下一个词元（通过温度确定），并会排除 C，将其作为候选词元。

  指定较低的值可获得随机程度较低的回答，指定较高的值可获得随机程度较高的回答。
- `TOP_K`：Top-K 可更改模型选择输出词元的方式。如果 top-K 设为 `1`，表示所选词元是模型词汇表的所有词元中概率最高的词元（也称为贪心解码）。如果 top-K 设为 `3`，则表示系统将从 3 个概率最高的词元（通过温度确定）中选择下一个词元。

  在每个词元选择步骤中，系统都会对概率最高的 top-K 词元进行采样。然后，系统会根据 top-P 进一步过滤词元，并使用温度采样选择最终的词元。

  指定较低的值可获得随机程度较低的回答，指定较高的值可获得随机程度较高的回答。
- `MAX_OUTPUT_TOKENS`：响应中可生成的词元数量上限。词元约为 4 个字符。100 个词元对应大约 60-80 个单词。

  指定较低的值可获得较短的回答，指定较高的值可获得可能较长的回答。

HTTP 方法和网址：

```
POST https://aiplatform.MREP_LOCATION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/MREP_LOCATION/endpoints/ENDPOINT_ID:generateContent
```

请求 JSON 正文：

```
{
    "contents": [
        {
            "role": "USER",
            "parts": [
                {
                    "text": "Why is sky blue?"
                }
            ]
        }
    ],
    "generationConfig": {
        "temperature": TEMPERATURE,
        "topP": TOP_P,
        "topK": TOP_K,
        "maxOutputTokens": MAX_OUTPUT_TOKENS
    }
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://aiplatform.MREP_LOCATION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/MREP_LOCATION/endpoints/ENDPOINT_ID:generateContent"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://aiplatform.MREP_LOCATION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/MREP_LOCATION/endpoints/ENDPOINT_ID:generateContent" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "The sky appears blue due to a phenomenon called Rayleigh
            scattering, where shorter blue wavelengths of sunlight are scattered
            more strongly by the Earth's atmosphere than longer red
            wavelengths."
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.06325052,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.03179867
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.09334688,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.027742893
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.17356819,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.025419652
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.07864238,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.020332353
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 5,
    "candidatesTokenCount": 33,
    "totalTokenCount": 38
  }
}
```

### REST

如需使用提示测试调优的模型，请发送 POST 请求并指定 `ENDPOINT_ID`。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `TUNING_JOB_REGION`：运行调优作业的区域。这也是上传调优后模型的默认区域。
- `ENDPOINT_ID`：来自 GET API 的调优的模型端点 ID。
- `TEMPERATURE`：温度 (temperature) 在生成回答期间用于采样，在应用 `topP` 和 `topK` 时会生成回答。温度可以控制词元选择的随机性。
  较低的温度有利于需要更少开放性或创造性回复的提示，而较高的温度可以带来更具多样性或创造性的结果。温度为 `0` 表示始终选择概率最高的词元。在这种情况下，给定提示的回复大多是确定的，但可能仍然有少量变化。

  如果模型返回的回答过于笼统、过于简短，或者模型给出后备回答，请尝试提高温度。 如果模型进入无限生成状态，将温度提高到至少 `0.1` 可能会改善结果。

   `1.0` 是建议的温度初始值。
- `TOP_P`：Top-P 可更改模型选择输出词元的方式。系统会按照概率从最高到最低的顺序选择 token，直到所选 token 的概率总和等于 top-P 值。例如，如果词元 A、B 和 C 的概率分别为 0.3、0.2 和 0.1，并且 top-P 值为 `0.5`，则模型将选择 A 或 B 作为下一个词元（通过温度确定），并会排除 C，将其作为候选词元。

  指定较低的值可获得随机程度较低的回答，指定较高的值可获得随机程度较高的回答。
- `TOP_K`：Top-K 可更改模型选择输出词元的方式。如果 top-K 设为 `1`，表示所选词元是模型词汇表的所有词元中概率最高的词元（也称为贪心解码）。如果 top-K 设为 `3`，则表示系统将从 3 个概率最高的词元（通过温度确定）中选择下一个词元。

  在每个词元选择步骤中，系统都会对概率最高的 top-K 词元进行采样。然后，系统会根据 top-P 进一步过滤词元，并使用温度采样选择最终的词元。

  指定较低的值可获得随机程度较低的回答，指定较高的值可获得随机程度较高的回答。
- `MAX_OUTPUT_TOKENS`：响应中可生成的词元数量上限。词元约为 4 个字符。100 个词元对应大约 60-80 个单词。

  指定较低的值可获得较短的回答，指定较高的值可获得可能较长的回答。

HTTP 方法和网址：

```
POST https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/endpoints/ENDPOINT_ID:generateContent
```

请求 JSON 正文：

```
{
    "contents": [
        {
            "role": "USER",
            "parts": [
                {
                    "text": "Why is sky blue?"
                }
            ]
        }
    ],
    "generationConfig": {
        "temperature": TEMPERATURE,
        "topP": TOP_P,
        "topK": TOP_K,
        "maxOutputTokens": MAX_OUTPUT_TOKENS
    }
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/endpoints/ENDPOINT_ID:generateContent"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/endpoints/ENDPOINT_ID:generateContent" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "The sky appears blue due to a phenomenon called Rayleigh
            scattering, where shorter blue wavelengths of sunlight are scattered
            more strongly by the Earth's atmosphere than longer red
            wavelengths."
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.06325052,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.03179867
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.09334688,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.027742893
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.17356819,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.025419652
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.07864238,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.020332353
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 5,
    "candidatesTokenCount": 33,
    "totalTokenCount": 38
  }
}
```

## 复制调优模型并在其他区域中提供

如需在全球端点上提供调优模型，请将现有调优模型从源区域（例如 `us` 或 `eu`）复制到 `global` 区域，创建全球端点，然后将模型部署到该端点。

如需了解详情，请参阅[复制模型文档](../../../machine-learning/model-registry/copy-model.md)。

> **注意：**全球区域不支持客户管理的加密密钥 (CMEK)，也不支持数据驻留区 (DRZ)。全球模型的调优模型工件（适配器）存储在美国区域，因为 Cloud Storage 不提供全球存储桶位置。

以下 REST 命令示例演示了如何将模型复制到全球区域、创建全球端点并部署模型：

- 将模型复制到全球区域：

  ```bash
  curl -X POST \
       -H "Authorization: Bearer $(gcloud auth print-access-token)" \
       -H "Content-Type: application/json; charset=utf-8" \
       -d '{
          "sourceModel": "projects/SRC_PROJECT_ID/locations/SRC_LOCATION/models/MODEL_ID"
        }' \
       "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/models:copy"
  ```
- 创建全球端点：

  ```bash
  curl -X POST \
       -H "Authorization: Bearer $(gcloud auth print-access-token)" \
       -H "Content-Type: application/json" \
       "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints" \
       -d '{
         "displayName": "tuned_global_endpoint"
       }'
  ```
- 将模型部署到全球端点：

  ```bash
  curl -X POST \
       -H "Authorization: Bearer $(gcloud auth print-access-token)" \
       -H "Content-Type: application/json" \
       "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/ENDPOINT_ID:deployModel" \
       -d '{
         "deployedModel": {
           "model": "projects/PROJECT_ID/locations/global/models/MODEL_ID",
           "displayName": "tuned_deploy_model",
           "automaticResources": {"minReplicaCount": 1, "maxReplicaCount": 1}
         }
       }'
  ```

## 删除经过调优的模型

如需删除经过调优的模型，请执行以下操作：

### REST

调用 [`models.delete`](../../../reference/rest/v1/projects.locations.models/delete.md) 方法。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `REGION`：经过调优的模型所在的区域。
- `MODEL_ID`：要删除的调优模型的 ID。

HTTP 方法和网址：

```
DELETE https://aiplatform.REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/models/MODEL_ID
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X DELETE \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://aiplatform.REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/models/MODEL_ID"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method DELETE `    -Headers $headers `    -Uri "https://aiplatform.REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/models/MODEL_ID" | Select-Object -Expand Content
```

您应该会收到一个成功的状态代码 (2xx) 和一个空响应。

### REST

调用 [`models.delete`](../../../reference/rest/v1/projects.locations.models/delete.md) 方法。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的[项目 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `REGION`：经过调优的模型所在的区域。
- `MODEL_ID`：要删除的调优模型的 ID。

HTTP 方法和网址：

```
DELETE https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/models/MODEL_ID
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
curl -X DELETE \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     "https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/models/MODEL_ID"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method DELETE `    -Headers $headers `    -Uri "https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/models/MODEL_ID" | Select-Object -Expand Content
```

您应该会收到一个成功的状态代码 (2xx) 和一个空响应。

## 调优和验证指标

您可以配置模型调优作业，以收集和报告模型调优和模型评估指标，然后在 **Agent Studio** 中直观呈现这些指标。

> **注意：**只有 Gemini 2.5 及更早的模型支持使用控制台查看调优指标。

1. 如需在 Google Cloud 控制台中查看调优后模型的详细信息，请前往 **Agent Studio** 页面。

   [前往 **Agent Studio**](https://console.cloud.google.com/agent-platform/generative/language/tuning?hl=zh-cn)
2. 在**调优和提炼**表格中，点击要查看指标的调优模型的名称。

   调优指标会显示在**监控**标签页下。

### 模型调优指标

模型调优作业会自动为模型收集以下调优指标：

- `/train_total_loss`：一个训练步长中调整数据集的损失。
- `/train_fraction_of_correct_next_step_preds`：一个训练步长中的词元准确率。单次推理由一系列预测的 token 组成。该指标衡量预测词元的准确率（与调优数据集中的标准答案相比）。
- `/train_num_predictions`：一个训练步长中的预测token数。

### 模型验证指标

您可以配置模型调优作业，以便为模型收集以下验证指标：

- `/eval_total_loss`：验证步骤中验证数据集的损失。
- `/eval_fraction_of_correct_next_step_preds`：一个验证步长中的词元准确率。单次推理由一系列预测的 token 组成。该指标衡量评估词元的准确率（与验证数据集中的标准答案相比）。
- `/eval_num_predictions`：一个验证步长中的预测词元数。

调优作业开始运行后，指标可视化即可使用。
随着调优的进行，它会实时更新。
如果您在创建调优作业时未指定验证数据集，则系统只提供调优指标的可视化内容。

## 后续步骤

- 了解如何[部署调优后的 Gemini 模型](../../deploy/overview.md#deploy-a-tuned-model)。
