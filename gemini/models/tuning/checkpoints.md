---
title: "在 Gemini 模型调优中使用检查点"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/checkpoints?hl=zh-cn
---

检查点是指模型在微调过程中特定时间点的状态快照。您可以在 Gemini 模型调优中使用中间检查点来执行以下操作：

- 保存调优进度。
- 比较中间检查点的性能。
- 选择出现过拟合之前性能最佳的检查点作为默认检查点。

对于周期数少于 10 个的调优作业，系统会大约在每个周期完成后保存一个检查点。对于周期数超过 10 个的调优作业，系统会以均匀分布的方式保存大约 10 个检查点，但最终检查点除外，该检查点会在所有周期训练完毕后立即保存。

> **注意：**本页面介绍监督式微调的基于周期的检查点。如需了解强化学习微调中基于步数的检查点 (`checkpointInterval`)，请参阅[作业状态、指标和监控](reinforcement-tuning/reinforcement-tuning-job/job-status-metrics-monitoring.md)。

中间检查点会随着调优进展按顺序[部署到新端点](../../machine-learning/general/deployment.md)。经过调优的模型端点表示默认检查点的端点，而经过调优的模型检查点包括所有检查点及其对应的端点。

> **注意：**经过调优的模型中列出的端点仅包括由调优作业创建的端点，并且每个检查点和相应端点的部署状态仅反映调优期间的状态。如果您在调优后手动[重新部署或取消部署](../../machine-learning/general/deployment.md#deploy_a_model_to_an_endpoint)经过调优的检查点，请查看 Model Registry 和**在线预测**控制台页面，以了解更新后的信息。

## 支持的模型

以下 Gemini 模型支持检查点：

#### 点击即可展开支持的模型

- [Gemini 3.8 Flash](../gemini/3-8-flash.md)
- [Gemini 3.5 Flash-Lite](../gemini/3-5-flash-lite.md)
- [Gemini 3.5 Flash](../gemini/3-5-flash.md)
- [Gemini 3.1 Flash-Lite](../gemini/3-1-flash-lite.md)
- [Gemini 2.5 Pro](../gemini/2-5-pro.md)
- [Gemini 2.5 Flash-Lite](../gemini/2-5-flash-lite.md)
- [Gemini 2.5 Flash](../gemini/2-5-flash.md)

如需详细了解 Gemini 模型版本，请参阅 [Google 模型](../google-models.md)以及[模型版本和生命周期](../model-versions.md)。

> **注意：**Google Gen AI SDK 支持检查点。Agent Platform SDK for Python 不支持检查点。

## 创建导出检查点的调优作业

您可以使用 Google Gen AI SDK 或 Google Cloud 控制台创建导出检查点的调优作业。

### 控制台

如需创建导出检查点的调优作业，请前往 **Agent Studio** 页面，然后选择**调优**标签页。如需了解详情，请参阅[对模型调优](../tuning.md)。

### Google Gen AI SDK

（预览版）您可以配置 [Gen AI Evaluation Service](../evaluation-overview.md)，以在每个检查点后自动运行评估。此评估配置适用于 `us-central1` 区域。

安装 Google Gen AI SDK：

```bash
pip install --upgrade google-genai
```

如需了解详情，请参阅相应的 [SDK 参考文档](https://googleapis.github.io/python-genai/)。

设置环境变量，以便将 Google Gen AI SDK 与 Gemini Enterprise Agent Platform 搭配使用：

```python
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=us-central1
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
        # Set to True to disable tuning intermediate checkpoints. Default is False.
        export_last_checkpoint_only=False,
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

## 列出调优作业的检查点

您可以在Google Cloud 控制台中查看已完成的调优作业的检查点，也可以使用 Google Gen AI SDK 列出这些检查点。

如果中间检查点处于停用状态，则只会显示或返回最终检查点。

### 控制台

1. 如需在 Google Cloud 控制台中找到经过调优的模型，请前往**调优**页面。

   [前往**调优**](https://console.cloud.google.com/agent-platform/generative/language/tuning?hl=zh-cn)
2. 在**调优**标签页中，找到您的模型，然后点击**监控**。

   系统会显示模型的调优指标和检查点。在每个指标图表中，检查点编号会以注解的形式显示，如下所示：

  - 对于每个周期，您都会看到一个步骤编号和一个周期编号。
  - 步骤编号指示保存检查点时的确切步骤。
  - 周期编号是检查点所属的估计周期编号，但已完成的调优作业的最终检查点除外，该检查点具有确切的周期编号。

### Google Gen AI SDK

```python
from google import genai
from google.genai.types import HttpOptions

client = genai.Client(http_options=HttpOptions(api_version="v1"))

# Get the tuning job and the tuned model.
# Eg. tuning_job_name = "projects/123456789012/locations/us-central1/tuningJobs/123456789012345"
tuning_job = client.tunings.get(name=tuning_job_name)

if tuning_job.tuned_model.checkpoints:
    for i, checkpoint in enumerate(tuning_job.tuned_model.checkpoints):
        print(f"Checkpoint {i + 1}: ", checkpoint)
# Example response:
# Checkpoint 1:  checkpoint_id='1' epoch=1 step=10 endpoint='projects/123456789012/locations/us-central1/endpoints/123456789000000'
# Checkpoint 2:  checkpoint_id='2' epoch=2 step=20 endpoint='projects/123456789012/locations/us-central1/endpoints/123456789012345'
```

## 查看模型详细信息和检查点

您可以在 Google Cloud 控制台中查看经过调优的模型，也可以使用 Google Gen AI SDK 获取模型详细信息（包括端点和检查点）。

模型的 `Endpoint` 字段会按如下所示进行更新：

- 它会根据默认检查点进行更新，表示调优作业在调优期间为更新后的默认检查点创建的端点。
- 如果不存在模型，或者调优作业未能获取模型，则 `Endpoint` 值为空。
- 如果未部署默认检查点（因为调优仍在进行中或是因为部署失败），则 `Endpoint` 值为空。

### 控制台

您可以在 Gemini Enterprise Agent Platform Model Registry 的“在线预测”**端点**页面中查看经过调优的模型。

1. 在 Google Cloud 控制台中，从 Agent Platform 部分进入 **Model Registry** 页面。

   [进入 Model Registry 页面](https://console.cloud.google.com/agent-platform/models?hl=zh-cn)
2. 点击模型的名称。

   系统随即显示模型的默认版本。
3. 点击**版本详情**标签页以查看模型版本的相关信息。

   请注意，**目标**为 `Large model`，**模型类型**为 `Foundation`，**来源**为 `Agent Studio tuning`。
4. 点击**部署和测试**标签页，查看在其中部署模型的端点。
5. 点击端点名称以前往**端点**页面，查看部署到该端点的检查点列表。对于每个检查点，系统都会显示模型版本 ID 和检查点 ID。 默认检查点由检查点 ID 旁边的 `default` 字样表示。

或者，您也可以在**调优作业详情**页面中查看检查点。如需查看此页面，请前往**调优**页面，然后点击一个调优作业。

[前往“调优”页面](https://console.cloud.google.com/agent-platform/studio/tuning?hl=zh-cn)

### Google Gen AI SDK

```python
from google import genai
from google.genai.types import HttpOptions

client = genai.Client(http_options=HttpOptions(api_version="v1"))

# Get the tuning job and the tuned model.
# Eg. tuning_job_name = "projects/123456789012/locations/us-central1/tuningJobs/123456789012345"
tuning_job = client.tunings.get(name=tuning_job_name)
tuned_model = client.models.get(model=tuning_job.tuned_model.model)
print(tuned_model)
# Example response:
# Model(name='projects/123456789012/locations/us-central1/models/1234567890@1', ...)

print(f"Default checkpoint: {tuned_model.default_checkpoint_id}")
# Example response:
# Default checkpoint: 2

if tuned_model.checkpoints:
    for _, checkpoint in enumerate(tuned_model.checkpoints):
        print(f"Checkpoint {checkpoint.checkpoint_id}: ", checkpoint)
# Example response:
# Checkpoint 1:  checkpoint_id='1' epoch=1 step=10
# Checkpoint 2:  checkpoint_id='2' epoch=2 step=20
```

如果您已将 Gen AI Evaluation Service 配置为在每个检查点后运行评估，请查看您为评估结果配置的 Cloud Storage 存储桶。

## 测试检查点

您可以在 Gemini Enterprise Agent Platform Model Registry 中查看检查点列表，并测试每个检查点。您也可以使用 Google Gen AI SDK 列出并测试您的检查点。

### 控制台

1. 如需在 Google Cloud 控制台中找到经过调优的模型，请前往**调优**页面。

   [前往**调优**](https://console.cloud.google.com/agent-platform/generative/language/tuning?hl=zh-cn)
2. 在**调优**标签页中，找到您的模型，然后点击**监控**。
3. 在**监控**窗格中的检查点表中，点击所选检查点旁边的**测试**链接。

### Google Gen AI SDK

```python
from google import genai
from google.genai.types import HttpOptions

client = genai.Client(http_options=HttpOptions(api_version="v1"))

# Get the tuning job and the tuned model.
# Eg. tuning_job_name = "projects/123456789012/locations/us-central1/tuningJobs/123456789012345"
tuning_job = client.tunings.get(name=tuning_job_name)

contents = "Why is the sky blue?"

# Predicts with the default checkpoint.
response = client.models.generate_content(
    model=tuning_job.tuned_model.endpoint,
    contents=contents,
)
print(response.text)
# Example response:
# The sky is blue because ...

# Predicts with Checkpoint 1.
checkpoint1_response = client.models.generate_content(
    model=tuning_job.tuned_model.checkpoints[0].endpoint,
    contents=contents,
)
print(checkpoint1_response.text)
# Example response:
# The sky is blue because ...

# Predicts with Checkpoint 2.
checkpoint2_response = client.models.generate_content(
    model=tuning_job.tuned_model.checkpoints[1].endpoint,
    contents=contents,
)
print(checkpoint2_response.text)
# Example response:
# The sky is blue because ...
```

## 选择新的默认检查点

您可以使用默认检查点来表示性能最佳的检查点。默认情况下，默认检查点是调优作业的最终检查点。

部署具有检查点的模型时，系统会部署默认检查点。

复制具有检查点的模型时，目标模型将具有与源模型相同的默认检查点 ID。系统会复制所有检查点，因此您可以为目标模型选择新的默认检查点。

如果您更新默认检查点，调优作业端点也会随之更新，并且您可以使用新端点进行推理。

### 控制台

1. 如需在 Google Cloud 控制台中找到经过调优的模型，请前往**调优**页面。

   [前往**调优**](https://console.cloud.google.com/agent-platform/generative/language/tuning?hl=zh-cn)
2. 在**调优**标签页中，找到您的模型，然后点击**监控**。
3. 在**监控**窗格中的检查点表中，点击目标检查点旁边的 more_vert **操作**，然后选择**设为默认**。
4. 点击**确认**。

   指标图表和检查点表会进行更新，以显示新的默认检查点。调优作业详情页面中的端点会进行更新，以显示新默认检查点的端点。

### Google Gen AI SDK

```python
from google import genai
from google.genai.types import HttpOptions, UpdateModelConfig

client = genai.Client(http_options=HttpOptions(api_version="v1"))

# Get the tuning job and the tuned model.
# Eg. tuning_job_name = "projects/123456789012/locations/us-central1/tuningJobs/123456789012345"
tuning_job = client.tunings.get(name=tuning_job_name)
tuned_model = client.models.get(model=tuning_job.tuned_model.model)

print(f"Default checkpoint: {tuned_model.default_checkpoint_id}")
print(f"Tuned model endpoint: {tuning_job.tuned_model.endpoint}")
# Example response:
# Default checkpoint: 2
# projects/123456789012/locations/us-central1/endpoints/123456789012345

# Set a new default checkpoint.
# Eg. checkpoint_id = "1"
tuned_model = client.models.update(
    model=tuned_model.name,
    config=UpdateModelConfig(default_checkpoint_id=checkpoint_id),
)

print(f"Default checkpoint: {tuned_model.default_checkpoint_id}")
print(f"Tuned model endpoint: {tuning_job.tuned_model.endpoint}")
# Example response:
# Default checkpoint: 1
# projects/123456789012/locations/us-central1/endpoints/123456789000000
```

## 后续步骤

- 详细了解 [Gemini 模型的监督式微调](supervised-tuning.md)。
- 详细了解 [Gemini 模型的偏好调优](preference-tuning.md)。
- 详细了解 [Gemini 模型的强化学习微调](reinforcement-tuning.md)。
