---
title: "多模态数据集"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/datasets?hl=zh-cn
---

> 如需查看多模态数据集示例，请在以下任一环境中运行“ 多模态数据集预览”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/multimodal-dataset/intro_vertex_ai_multimodal_dataset.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fmultimodal-dataset%2Fintro_vertex_ai_multimodal_dataset.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fmultimodal-dataset%2Fintro_vertex_ai_multimodal_dataset.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/multimodal-dataset/intro_vertex_ai_multimodal_dataset.ipynb)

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

借助 Agent Platform 上的多模态数据集，您可以创建、管理、共享和使用多模态数据集来完成生成式 AI 相关的任务。多模态数据集提供以下主要功能：

- 可以从 BigQuery、DataFrame 或者 Cloud Storage 中的 JSONL 文件加载数据集。
- 数据集创建一次后，即可在各种服务类型（例如[监督式微调](../tuning/supervised-tuning.md)和批量预测）中使用，从而避免数据重复和格式问题。
- 将所有生成式 AI 数据集保存在一个受管理的统一位置。
- 验证架构和结构，量化下游任务所需的资源，从而帮助您在开始任务之前发现错误并估算费用。

可以通过 [Agent Platform SDK](../../machine-learning/python-sdk/use-sdk.md) 或 [REST API](../../reference/rest/v1beta1/projects.locations.datasets.md) 使用多模态数据集。

多模态数据集是 [Agent Platform 上的一种托管式数据集](../../machine-learning/datasets/overview.md)。它们与其他类型的托管式数据集在以下方面有所不同：

- 多模态数据集可以包含任何模态的数据（文本、图片、音频、视频）。其他类型的托管式数据集只能包含单一模态的数据。
- 多模态数据集只能用于 Agent Platform 上的生成式 AI 服务，例如使用生成模型进行调优和批量预测。其他类型的托管式数据集只能用于 Agent Platform 预测模型。
- 多模态数据集支持其他方法，例如 `assemble` 和 `assess`，这些方法可用于预览数据、验证请求和估算费用。
- 多模态数据集存储在 BigQuery 中，而 BigQuery 针对大型数据集进行了优化。

## 准备工作

1. [安装并初始化 Agent Platform SDK for Python](../../machine-learning/start/install-sdk.md)
2. 导入以下库并创建客户端：

   ```
   import agentplatform
   from agentplatform.types import (
       GeminiExample,
       GeminiRequestReadConfig,
       GeminiTemplateConfig,
   )

   # To use related features, such as tuning and batch prediction, you may also
   # need to import the Google Gen AI SDK:
   from google import genai
   from google.genai.types import Content, Part

   # Create a client for multimodal dataset operations.
   client = agentplatform.Client(project="PROJECT_ID", location="LOCATION")
   ```

## 创建数据集

您可以从各种来源创建多模态 [`dataset`](../../reference/rest/v1beta1/projects.locations.datasets.md)：

- 从 Pandas DataFrame

  ```python
  my_dataset = client.datasets.create_from_pandas(
      dataframe=my_dataframe,
      target_table_id=table_id    # optional
  )
  ```
- 从 [BigQuery DataFrame](https://docs.cloud.google.com/bigquery/docs/bigquery-dataframes-introduction?hl=zh-cn)：

  ```python
  my_dataset = client.datasets.create_from_bigframes(
      dataframe=my_dataframe,
      target_table_id=table_id    # optional
  )
  ```
- 从 BigQuery 表

  ```python
  my_dataset_from_bigquery = client.datasets.create_from_bigquery(
      bigquery_uri="bq://projectId.datasetId.tableId"
  )
  ```
- 从 BigQuery 表（使用 REST API）

  ```bash
  curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT/locations/LOCATION/datasets" \
  -d '{
    "display_name": "TestDataset",
    "metadataSchemaUri": "gs://google-cloud-aiplatform/schema/dataset/metadata/multimodal_1.0.0.yaml",
    "metadata": {
      "inputConfig": {
        "bigquery_source": {
          "uri": "bq://projectId.datasetId.tableId"
        }
      }
    }
  }'
  ```
- 从 Cloud Storage 中的 JSONL 文件。在以下示例中，JSONL 文件中的请求已针对 Gemini 完成格式设置，因此无需进行组装。

  ```python
  my_dataset = client.datasets.create_from_gemini_request_jsonl(
    gcs_uri = gcs_uri_of_jsonl_file,
  )
  ```
- 从现有的多模态数据集

  ```python
  # Load dataset based on its name. This accepts a full resource name or a
  # dataset ID.
  same_dataset = client.datasets.get_multimodal_dataset(name=dataset_name)
  ```

## 构建并附加读取配置

读取配置 (`GeminiRequestReadConfig`) 定义了如何将多模态数据集转换为可传递给模型的格式。它包含一个模板，其中包含在组装期间替换为相应数据集列的值的占位符。运行调优作业或批量预测作业时都需要用到模板。

### Agent Platform SDK

1. 构建读取配置。您可以通过以下两种方式构建：

   ```python
   read_config = GeminiRequestReadConfig.single_turn_template(
           prompt="This is the image: {image_uris}",
           response="{labels}",
           system_instruction='You are a botanical image classifier. Analyze the provided image '
                   'and determine the most accurate classification of the flower.'
                   'These are the only flower categories: [\'daisy\', \'dandelion\', \'roses\', \'sunflowers\', \'tulips\'].'
                   'Return only one category per image.'
   )
   ```

   ```python
   # Define a GeminiExample
   gemini_example = GeminiExample(
     contents=[
         Content(role="user", parts=[Part.from_text(text="This is the image: {image_uris}")]),
         Content(role="model", parts=[Part.from_text(text="This is the flower class: {label}.")]),
         Content(role="user", parts=[Part.from_text(text="Your response should only contain the class label.")]),
         Content(role="model", parts=[Part.from_text(text="{label}")]),

         # Optional: If you specify a field_mapping, you can use different placeholder values. For example:
         # Content(role="user", parts=[Part.from_text(text="This is the image: {uri_placeholder}")]),
         # Content(role="model", parts=[Part.from_text(text="This is the flower class: {flower_placeholder}.")]),
         # Content(role="user", parts=[Part.from_text(text="Your response should only contain the class label.")]),
         # Content(role="model", parts=[Part.from_text(text="{flower_placeholder}")]),
     ],
     system_instruction=Content(
         parts=[
             Part.from_text(
                 text='You are a botanical image classifier. Analyze the provided image '
                 'and determine the most accurate classification of the flower.'
                 'These are the only flower categories: [\'daisy\', \'dandelion\', \'roses\', \'sunflowers\', \'tulips\'].'
                 'Return only one category per image.'
             )
         ]
     ),
   )

   # Construct the read config, specifying a map for the placeholders.
   read_config = GeminiRequestReadConfig(
       template_config=GeminiTemplateConfig(
           gemini_example=gemini_example,

           # Optional: Map the template placeholders to the column names of your dataset.
           # Not required if the template placeholders are column names of the dataset.
           # field_mapping={"uri_placeholder": "image_uris", "flower_placeholder": "labels"},
       ),
   )
   ```

  - 使用 `GeminiRequestReadConfig.single_turn_template` 辅助方法：

  - 手动从 `GeminiExample` 构建读取配置，这样可以实现更精细的粒度，例如可以用在多轮对话中。以下代码示例还包含一些被注释掉的用于指定 `field_mapping` 的可选代码，这些代码可让您使用占位符名称来替代数据集列名。例如：

2. 将模板附加到数据集并保留更改：

   ```python
   my_dataset.set_read_config(read_config=read_config)
   my_dataset = client.datasets.update_multimodal_dataset(multimodal_dataset=my_dataset)
   ```

### REST

调用 [`patch`](../../reference/rest/v1beta1/projects.locations.datasets/patch.md) 方法，并用以下内容更新 `metadata` 字段：

- BigQuery 表的 URI。对于从 BigQuery 表创建的数据集，这是您的来源 `bigquery_uri`。对于从其他来源（例如 JSONL 或 DataFrame）创建的数据集，这是从其复制数据的 BigQuery 表。
- [`gemini_template_config`](../../reference/rest/Shared.Types/GeminiRequestReadConfig.md#GeminiTemplateConfig)。

```bash
curl -X PATCH \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
-d $'{
  "metadata": {
    "input_config": {
      "bigquery_source": {
        "uri": "bq://projectId.datasetId.tableId"
      }
    },
    "gemini_template_config_source": {
      "gemini_template_config": {
        "gemini_example": {
          "contents": [
            {
              "role": "user",
              "parts": [
                {
                  "text": "This is the image: {image_uris}"

                }
              ]
            },
            {
              "role": "model",
              "parts": [
                {
                  "text": "response"
                }
              ]
            }
          ]
        "systemInstruction": {
            "parts": [
                {
                    "text": "You are a botanical image classifier."
                }
            ]
          }
        }
      }
    }
  }
}' \
"https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID?updateMask=metadata"
```

## （可选）组装数据集

[`assemble`](../../reference/rest/v1beta1/projects.locations.datasets/assemble.md) 方法会应用读取配置来转换数据集，并将输出存储在新的 BigQuery 表中。这样，您就可以在将数据传递给模型之前预览数据。

默认情况下，系统会使用附加到数据集的读取配置，不过您可以传递 `gemini_request_read_config` 来替换默认行为。

### Agent Platform SDK

`assemble` 方法会返回一个 `(table_id, dataframe)` 元组。传递 `load_dataframe=True`，以便同时将组合表作为 DataFrame 加载以供检查。

```python
table_id, assembly = client.datasets.assemble(
    name=my_dataset.name,
    gemini_request_read_config=read_config,    # optional if attached to the dataset
    load_dataframe=True,
)

# Inspect the results
assembly.head()
```

### REST

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
"https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID:assemble" \
-d '{}'
```

例如，假设您的多模态数据集包含以下数据：

| 行 | image_uris | 标签 |
| --- | --- | --- |
| 1 | gs://cloud-samples-data/ai-platform/flowers/daisy/1396526833_fb867165be_n.jpg | 雏菊 |

之后，`assemble` 方法会创建一个名为 `table_id` 的新 BigQuery 表，其中每行都包含[请求正文](../../reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md#request-body)。例如：

```json
{
  "contents": [
    {
      "parts": [
        {
          "text": "This is the image: "
        },
        {
          "fileData": {
            "fileUri": "gs://cloud-samples-data/ai-platform/flowers/daisy/1396526833_fb867165be_n.jpg",
            "mimeType": "image/jpeg"
          }
        }
      ],
      "role": "user"
    },
    {
      "parts": [
        {
          "text": "daisy"
        }
      ],
      "role": "model"
    }
  ],
  "systemInstruction": {
    "parts": [
      {
        "text": "You are a botanical image classifier. Analyze the provided image and determine the most accurate classification of the flower.These are the only flower categories: ['daisy', 'dandelion', 'roses', 'sunflowers', 'tulips'].Return only one category per image."
      }
    ]
  }
}
```

## 模型调优

您可以使用多模态数据集[对 Gemini 模型进行调优](../tuning/supervised-tuning/use.md)。

### （可选）验证数据集

评估数据集，检查其中是否包含错误，例如数据集格式错误或模型错误。

### Agent Platform SDK

调用 `assess_tuning_validity()`。 默认情况下，系统会使用附加到数据集的读取配置，不过您可以传递 `gemini_request_read_config` 来替换默认行为。

```python
# Attach the read configuration to the dataset.
my_dataset.set_read_config(read_config=read_config)
my_dataset = client.datasets.update_multimodal_dataset(multimodal_dataset=my_dataset)

# Validation for tuning
validation = client.datasets.assess_tuning_validity(
    dataset_name=my_dataset.name,
    model_name="gemini-3.5-flash",
    dataset_usage="SFT_TRAINING"
)

# Inspect validation result
validation.errors
```

### REST

调用 `assess` 方法并提供 [`TuningValidationAssessmentConfig`](../../reference/rest/v1beta1/projects.locations.datasets/assess.md#TuningValidationAssessmentConfig)。

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
"https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID:assess" \
-d '{
  "tuningValidationAssessmentConfig": {
    "modelName": "projects/PROJECT_ID/locations/LOCATION/models/gemini-3.5-flash",
    "datasetUsage": "SFT_TRAINING"
  }
}'
```

### （可选）估算资源用量

评估数据集，以估算调优作业所需的 token 数和计费字符数。

### Agent Platform SDK

调用 `assess_tuning_resources()`。

```python
# Resource estimation for tuning.
tuning_resources = client.datasets.assess_tuning_resources(
    dataset_name=my_dataset.name,
    model_name="gemini-3.5-flash"
)

print(tuning_resources)
# For example, TuningResourceUsageAssessmentResult(token_count=362688, billable_character_count=122000)
```

### REST

调用 `assess` 方法并提供 [`TuningResourceUsageAssessmentConfig`](../../reference/rest/v1beta1/projects.locations.datasets/assess.md#TuningResourceUsageAssessmentConfig)。

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
"https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID:assess" \
-d '{
  "tuningResourceUsageAssessmentConfig": {
    "modelName": "projects/PROJECT_ID/locations/LOCATION/models/gemini-3.5-flash"
  }
}'
```

### 运行调优作业

使用 Google Gen AI SDK 启动调优作业，并传入多模态数据集的资源名称。数据集必须具有附加的读取配置。

### Google Gen AI SDK

```python
from google import genai
from google.genai.types import HttpOptions, CreateTuningJobConfig

genai_client = genai.Client(http_options=HttpOptions(api_version="v1"))

tuning_job = genai_client.tunings.tune(
  base_model="gemini-3.5-flash",
  # Pass the resource name of the Multimodal Dataset, not the dataset object
  training_dataset={
      "vertex_dataset_resource": my_multimodal_dataset.name
  },
  # Optional
  config=CreateTuningJobConfig(
      validation_dataset={
          "vertex_dataset_resource": my_multimodal_validation_dataset.name
      },
      tuned_model_display_name="Example tuning job"),
)
```

如需了解详情，请参阅[创建调优作业](../tuning/supervised-tuning/use.md#create_a_text_model_supervised_tuning_job)。

## 批量预测

您可以使用多模态数据集来获取[批量预测结果](batch-inference.md)。

### （可选）验证数据集

评估数据集，检查其中是否包含错误，例如数据集格式错误或模型错误。

### Agent Platform SDK

调用 `assess_batch_prediction_validity()`。 默认情况下，系统会使用附加到数据集的读取配置，不过您可以传递 `gemini_request_read_config` 来替换默认行为。

```python
# Attach the read configuration to the dataset.
my_dataset.set_read_config(read_config=read_config)
my_dataset = client.datasets.update_multimodal_dataset(multimodal_dataset=my_dataset)

# Validation for batch prediction
validation = client.datasets.assess_batch_prediction_validity(
    dataset_name=my_dataset.name,
    model_name="gemini-3.5-flash"
)

# Inspect validation result
validation.errors
```

### REST

调用 `assess` 方法并提供 [`batchPredictionValidationAssessmentConfig`](../../reference/rest/v1beta1/projects.locations.datasets/assess.md#BatchPredictionValidationAssessmentConfig)。

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
"https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID:assess" \
-d '{
  "batchPredictionValidationAssessmentConfig": {
    "modelName": "projects/PROJECT_ID/locations/LOCATION/models/gemini-3.5-flash",
  }
}'
```

### （可选）估算资源用量

评估数据集，以估算作业所需的 token 数。

### Agent Platform SDK

调用 `assess_batch_prediction_resources()`。

```python
batch_prediction_resources = client.datasets.assess_batch_prediction_resources(
    dataset_name=my_dataset.name,
    model_name="gemini-3.5-flash"
)

print(batch_prediction_resources)
# For example, BatchPredictionResourceUsageAssessmentResult(token_count=362688, audio_token_count=122000)
```

### REST

调用 `assess` 方法并提供 [`batchPredictionResourceUsageAssessmentConfig`](../../reference/rest/v1beta1/projects.locations.datasets/assess.md#BatchPredictionResourceUsageAssessmentConfig)。

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
"https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID:assess" \
-d '{
  "batchPredictionResourceUsageAssessmentConfig": {
    "modelName": "projects/PROJECT_ID/locations/LOCATION/models/gemini-3.5-flash"
  }
}'
```

### 运行批量预测作业

您可以通过传递包含所组装输出的 BigQuery`table_id`，使用多模态数据集进行批量预测：

### Google Gen AI SDK

```python
from google import genai
from google.genai.types import HttpOptions

# Attach the read configuration to the dataset.
my_dataset.set_read_config(read_config=read_config)
my_dataset = client.datasets.update_multimodal_dataset(multimodal_dataset=my_dataset)

# Assemble the dataset to get the assembled BigQuery table.
table_id, _ = client.datasets.assemble(name=my_dataset.name)

genai_client = genai.Client(http_options=HttpOptions(api_version="v1"))

job = genai_client.batches.create(
    model="gemini-3.5-flash",
    src=f"bq://{table_id}",
)
```

如需了解详情，请参阅[请求批量预测作业](batch-inference/new-job-from-bigquery.md#submit)。

## 限制

- 只能在生成式 AI 功能中使用多模态数据集。非生成式 AI 功能（例如 [AutoML 训练](../../machine-learning/training/automl-training-overview.md)和[自定义训练](../../machine-learning/training/overview.md)）无法使用多模态数据集。
- 多模态数据集只能与 Google 模型（例如 Gemini）搭配使用；它们不能与第三方模型搭配使用。

## 价格

在您对模型进行调优或运行批量预测作业时，系统会向您收取[生成式 AI 用量](../../generative-ai/pricing.md)费用以及 [BigQuery](https://cloud.google.com/bigquery/pricing?hl=zh-cn) 数据集查询费用。

在您创建、组装或评估多模态数据集时，系统会向您收取在 [BigQuery](https://cloud.google.com/bigquery/pricing?hl=zh-cn) 中存储和查询多模态数据集而产生的费用。具体而言，您需要按如下方式为以下操作使用的底层服务支付费用：

- `Create` 个数据集

  - 从现有 BigQuery 表或 DataFrame 创建的数据集不会产生额外的存储费用。这是因为我们使用的是[逻辑视图](https://docs.cloud.google.com/bigquery/docs/views-intro?hl=zh-cn)，而不是存储另一份数据副本。
  - 从其他来源创建的数据集会将数据复制到新的 BigQuery 表中，这会在 BigQuery 中产生存储费用。例如，活跃逻辑存储空间的费用为每月每 GiB 0.02 美元。

- `Assemble` 个数据集

  - 此方法会创建一个新的 BigQuery 表，其中包含采用模型请求格式的完整数据集，这会在 BigQuery 中产生存储费用。例如，活跃逻辑存储空间的费用为每月每 GiB 0.02 美元。
  - 此方法还会读取数据集一次，而这会在 BigQuery 中产生查询费用。例如，按需计算价格为每 TiB 6.25 美元。

- `Assess` 会读取数据集一次，这会在 BigQuery 中产生查询费用。例如，按需计算价格为每 TiB 6.25 美元。

您可使用[价格计算器](https://cloud.google.com/products/calculator?hl=zh-cn)根据您的预计使用情况来估算费用。
