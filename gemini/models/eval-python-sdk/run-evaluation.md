---
title: "运行评估"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/run-evaluation?hl=zh-cn
---

您可以使用 [Agent Platform SDK for Python](../../machine-learning/python-sdk/use-python-sdk.md) 的[生成式 AI 评估模块](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.evaluation?hl=zh-cn)，以编程方式使用 Gen AI Evaluation Service API 评估生成式语言模型和应用。本页介绍了如何使用 Agent Platform SDK 运行评估。请注意，大规模评估只能使用 REST API 进行。

## 准备工作

如需开始运行评估，请先满足以下前提条件。

### 安装 Agent Platform SDK

如需通过 Agent Platform SDK for Python 安装生成式 AI Evaluation 模块，请运行以下命令：

```bash
!pip install -q google-cloud-aiplatform[evaluation]
```

如需了解详情，请参阅[安装 Agent Platform SDK for Python](../../machine-learning/start/install-sdk.md)。

### 对 Agent Platform SDK 进行身份验证

安装 Agent Platform SDK for Python 后，您需要进行身份验证。以下主题介绍了在本地工作以及使用 Colaboratory 时如何向 Agent Platform SDK 进行身份验证：

- 如果您是在本地开发，请在本地环境中设置[应用默认凭证 (ADC)](https://docs.cloud.google.com/docs/authentication/application-default-credentials?hl=zh-cn)：

  1. [安装](https://docs.cloud.google.com/sdk/docs/install?hl=zh-cn) Google Cloud CLI，然后通过运行以下命令对其进行[初始化](https://docs.cloud.google.com/sdk/docs/initialize?hl=zh-cn)：

     ```bash
     gcloud init
     ```
  2. 为您的 Google 账号创建本地身份验证凭证：

     ```bash
     gcloud auth application-default login
     ```

     系统会显示登录屏幕。在您登录后，您的凭据会存储在 ADC 使用的本地凭据文件中。如需了解详情，请参阅[为本地开发环境设置 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

- 在 Colaboratory 中，在 Colab 单元中运行以下命令以进行身份验证：

  ```python
  from google.colab import auth
  auth.authenticate_user()
  ```

  此命令将打开一个窗口，您可在其中完成身份验证。

### 了解服务账号

Gen AI Evaluation Service 使用[服务账号](https://docs.cloud.google.com/iam/docs/principals-overview?hl=zh-cn#service-account)从 [Gemini Enterprise Agent Platform 中的 Gemini API](../start.md) 获取基于模型的评估指标的预测结果。此服务账号会在 Gen AI Evaluation Service 收到第一个请求时自动预配。

| 名称 | 说明 | 电子邮件地址 | 角色 |
| --- | --- | --- | --- |
| Agent Platform Rapid Eval Service Agent | 用于为基于模型的评估获取预测结果的服务账号。 | `service-PROJECT_NUMBER@gcp-sa-vertex-eval.iam.gserviceaccount.com` | `roles/aiplatform.rapidevalServiceAgent` |

与快速评估服务代理关联的权限包括：

| 角色 | 权限 |
| --- | --- |
| Vertex AI Rapid Eval Service Agent (`roles/aiplatform.rapidevalServiceAgent`) | `aiplatform.endpoints.predict` |

## 运行评估

使用 `EvalTask` 类针对以下用例运行评估：

- [基于模型的指标](../../index.md#metrics-model-based)

  - [使用现有示例](../../index.md#metrics-examples)
  - [使用模板化接口](../../index.md#metrics-template)
  - [从零开始定义指标](../../index.md#metrics-freeform)
  - [评估翻译模型](../../index.md#translation)

- [基于计算的指标](../../index.md#metrics-computation)
- [大规模运行评估](../../index.md#batch-eval)
- [其他指标自定义](../../index.md#metrics-custom)
- [提高速率限制和配额](../../index.md#increase-quota)

### `EvalTask` 类

`EvalTask` 类可帮助您根据特定任务评估模型和应用。为了公平地比较生成模型，您通常需要使用特定指标针对固定的评估数据集重复评估各种模型和提示模板。在一次评估运行中同时评估多个指标也很重要。

`EvalTask` 还与 [Gemini Enterprise Agent Platform 上的实验](../../machine-learning/experiments/intro-vertex-ai-experiments.md)集成，可帮助您跟踪每次评估运行的配置和结果。Gemini Enterprise Agent Platform 上的实验功能可帮助管理和解读评估结果，使您能够做出明智的决策。

以下示例演示了如何实例化 `EvalTask` 类并运行评估：

```python
from vertexai.evaluation import (
    EvalTask,
    PairwiseMetric,
    PairwiseMetricPromptTemplate,
    PointwiseMetric,
    PointwiseMetricPromptTemplate,
    MetricPromptTemplateExamples,
)

eval_task = EvalTask(
    dataset=DATASET,
    metrics=[METRIC_1, METRIC_2, METRIC_3],
    experiment=EXPERIMENT_NAME,
)

eval_result = eval_task.evaluate(
    model=MODEL,
    prompt_template=PROMPT_TEMPLATE,
    experiment_run=EXPERIMENT_RUN,
)
```

## 使用基于模型的指标运行评估

对于[基于模型的指标](../determine-eval.md)，请使用 `PointwiseMetric` 和 `PairwiseMetric` 类来定义根据您的特定标准量身定制的指标。使用以下选项运行评估：

- [使用现有示例](../../index.md#metrics-examples)
- [使用模板化接口](../../index.md#metrics-template)
- [从零开始定义指标](../../index.md#metrics-freeform)

### 使用基于模型的指标示例

您可以在 Agent Platform SDK 中直接使用内置常量 `Metric Prompt Template Examples`。或者，您也可以在自由形式指标定义界面中修改并合并它们。

如需查看涵盖大多数主要用例的指标提示词模板示例的完整列表，请参阅[指标提示词模板](metrics-templates.md)。

### 控制台

在 Colab Enterprise 笔记本中运行评估时，您可以直接从 Google Cloud 控制台中访问指标提示词模板。

1. 点击您首选的 [Gen AI Evaluation Service 笔记本](../evaluation-overview.md#notebooks_for_evaluation_use_cases)的链接。
2. 相应笔记本随即会在 GitHub 中打开。点击**在 Colab Enterprise 中打开**。如果对话框要求您启用 API，请点击**启用**。
3. 点击边栏中的 **Gen AI Evaluation** 图标。系统会打开**预构建的指标模板**面板。
4. 选择**逐点**或**成对**指标。
5. 点击您要使用的指标，例如**流畅度**。系统会显示相应指标的代码示例。
6. 点击**复制**以复制代码示例。（可选）点击**自定义**可更改指标的预设字段。
7. 将代码示例粘贴到笔记本中。

### Agent Platform SDK

以下 Agent Platform SDK 示例展示了如何使用 `MetricPromptTemplateExamples` 类来定义指标：

```python
# View all the available examples of model-based metrics
MetricPromptTemplateExamples.list_example_metric_names()

# Display the metric prompt template of a specific example metric
print(MetricPromptTemplateExamples.get_prompt_template('fluency'))

# Use the pre-defined model-based metrics directly
eval_task = EvalTask(
    dataset=EVAL_DATASET,
    metrics=[MetricPromptTemplateExamples.Pointwise.FLUENCY],
)

eval_result = eval_task.evaluate(
    model=MODEL,
)
```

### 使用基于模型的指标模板化接口

使用 Agent Platform SDK 中的 `PointwiseMetricPromptTemplate` 和 `PairwiseMetricPromptTemplate` 类填充 `Criteria` 和 `Rating Rubrics` 等字段，以自定义指标。如果您未提供输入内容，系统会为某些字段（例如 `Instruction`）分配默认值。

（可选）您可以指定 `input_variables`，它是指标提示模板用于生成基于模型的评估结果的输入字段列表。默认情况下，对于点状指标，系统会包含模型的 `response` 列；对于成对指标，系统会同时包含候选模型的 `response` 和 `baseline_model_response` 列。

如需了解详情，请参阅[指标提示词模板](metrics-templates.md#structure-template)中的“构建指标提示词模板的结构”部分。

```python
# Define a pointwise metric with two custom criteria
custom_text_quality = PointwiseMetric(
    metric="custom_text_quality",
    metric_prompt_template=PointwiseMetricPromptTemplate(
        criteria={
          "fluency": "Sentences flow smoothly and are easy to read, avoiding awkward phrasing or run-on sentences. Ideas and sentences connect logically, using transitions effectively where needed.",
          "entertaining": "Short, amusing text that incorporates emojis, exclamations and questions to convey quick and spontaneous communication and diversion.",
        },
        rating_rubric={
          "1": "The response performs well on both criteria.",
          "0": "The response is somewhat aligned with both criteria",
          "-1": "The response falls short on both criteria",
        },
        input_variables=["prompt"],
    ),
)

# Display the serialized metric prompt template
print(custom_text_quality.metric_prompt_template)

# Run evaluation using the custom_text_quality metric
eval_task = EvalTask(
    dataset=EVAL_DATASET,
    metrics=[custom_text_quality],
)
eval_result = eval_task.evaluate(
    model=MODEL,
)
```

### 使用基于模型的指标不加格式 SDK 接口

为了在自定义指标提示词模板时获得更大的灵活性，您可以直接使用自由形式界面（可接受直接字符串输入）来定义指标。

```python
# Define a pointwise multi-turn chat quality metric
pointwise_chat_quality_metric_prompt = """Evaluate the AI's contribution to a meaningful conversation, considering coherence, fluency, groundedness, and conciseness.
 Review the chat history for context. Rate the response on a 1-5 scale, with explanations for each criterion and its overall impact.

# Conversation History
{history}

# Current User Prompt
{prompt}

# AI-generated Response
{response}
"""

freeform_multi_turn_chat_quality_metric = PointwiseMetric(
    metric="multi_turn_chat_quality_metric",
    metric_prompt_template=pointwise_chat_quality_metric_prompt,
)

# Run evaluation using the freeform_multi_turn_chat_quality_metric metric
eval_task = EvalTask(
    dataset=EVAL_DATASET,
    metrics=[freeform_multi_turn_chat_quality_metric],
)
eval_result = eval_task.evaluate(
    model=MODEL,
)
```

## 评估翻译模型

如需评估翻译模型，您可以在使用 Agent Platform SDK 时指定 [BLEU](../determine-eval.md#computation-metrics)、[MetricX](https://github.com/google-research/metricx) 或 [COMET](https://huggingface.co/Unbabel/wmt22-comet-da) 作为评估指标。

```python
#Prepare the dataset for evaluation.
sources = [
    "Dem Feuer konnte Einhalt geboten werden",
    "Schulen und Kindergärten wurden eröffnet.",
]

responses = [
    "The fire could be stopped",
    "Schools and kindergartens were open",
]

references = [
    "They were able to control the fire.",
    "Schools and kindergartens opened",
]

eval_dataset = pd.DataFrame({
    "source": sources,
    "response": responses,
    "reference": references,
})

# Set the metrics.

metrics = [
    "bleu",
    pointwise_metric.Comet(),
    pointwise_metric.MetricX(),
]

eval_task = evaluation.EvalTask(
    dataset=eval_dataset,
    metrics=metrics,
)
eval_result = eval_task.evaluate()
```

## 使用基于计算的指标运行评估

您可以单独使用[基于计算的指标](../determine-eval.md#computation-metrics)，也可以将其与基于模型的指标结合使用。

```python
# Combine computation-based metrics "ROUGE" and "BLEU" with model-based metrics
eval_task = EvalTask(
    dataset=EVAL_DATASET,
    metrics=["rouge_l_sum", "bleu", custom_text_quality],
)
eval_result = eval_task.evaluate(
    model=MODEL,
)
```

## 大规模运行评估

如果您有大型评估数据集，或者需要在生产环境中定期运行评估，可以使用 Gen AI Evaluation Service 中的 `EvaluateDataset` API 来大规模运行评估。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_NUMBER`：您的[项目编号](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#identifiers)。
- `DATASET_URI`：包含评估实例的 JSONL 文件的 Cloud Storage 路径。文件中的每一行都应代表一个实例，其中的键对应于 `metric_prompt_template` 中用户定义的输入字段（对于基于模型的指标）或必需的输入参数（对于基于计算的指标）。您只能指定一个 JSONL 文件。以下示例是适用于逐点评估实例的一行内容：

  ```
  {"response": "The Roman Senate was filled with exuberance due to Pompey's defeat in Asia."}
  ```
- `METRIC_SPEC`：您用于评估的一个或多个[指标规范](../../reference/models/evaluation.md)。大规模运行评估时，您可以使用以下指标规范：`"pointwise_metric_spec"`、`"pairwise_metric_spec"`、`"exact_match_spec"`、`"bleu_spec"` 和 `"rouge_spec"`。
- `METRIC_SPEC_FIELD_NAME`：所选指标规范的必填字段。例如，`"metric_prompt_template"`
- `METRIC_SPEC_FIELD_CONTENT`：所选指标规范的字段内容。例如，您可以将以下字段内容用于逐点评估：`"Evaluate the fluency of this sentence: {response}. Give score from 0 to       1. 0 - not fluent at all. 1 - very fluent."`
- `OUTPUT_BUCKET`：您要在其中存储评估结果的 Cloud Storage 存储桶的名称。

HTTP 方法和网址：

```
POST https://us-central1-aiplatform.googleapis.com/v1beta1/projects/PROJECT_NUMBER/locations/us-central1/evaluateDataset
```

请求 JSON 正文：

```
{
  "dataset": {
    "gcs_source": {
      "uris": "DATASET_URI"
    }
  },
  "metrics": [
    {
      METRIC_SPEC: {
        METRIC_SPEC_FIELD_NAME: METRIC_SPEC_FIELD_CONTENT
      }
    }
  ],
  "output_config": {
    "gcs_destination": {
      "output_uri_prefix": "OUTPUT_BUCKET"
    }
  }
}
```

如需发送请求，请选择以下方式之一：

#### curl

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://us-central1-aiplatform.googleapis.com/v1beta1/projects/PROJECT_NUMBER/locations/us-central1/evaluateDataset"
```

#### PowerShell

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://us-central1-aiplatform.googleapis.com/v1beta1/projects/PROJECT_NUMBER/locations/us-central1/evaluateDataset" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应。

#### 响应

```
{
  "name": "projects/PROJECT_NUMBER/locations/us-central1/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1beta1.EvaluateDatasetOperationMetadata",
    "genericMetadata": {
      "createTime": CREATE_TIME,
      "updateTime": UPDATE_TIME
    }
  },
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1beta1.EvaluateDatasetResponse",
    "outputInfo": {
      "gcsOutputDirectory": "gs://OUTPUT_BUCKET/evaluation_GENERATION_TIME"
    }
  }
}
```

您可以使用在响应中收到的 `OPERATION_ID` 来请求评估状态：

```
curl -X GET \
  -H "Authorization: Bearer "$(gcloud auth application-default print-access-token) \
  -H "Content-Type: application/json; charset=utf-8" \
  "https://us-central1-aiplatform.googleapis.com/v1beta1/projects/PROJECT_NUMBER/locations/us-central1/operations/OPERATION_ID"
```

## 其他指标自定义

如果您需要进一步自定义指标，例如为基于模型的指标选择其他评判模型，或定义新的基于计算的指标，则可以使用 Agent Platform SDK 中的 `CustomMetric` 类。如需了解详情，请参阅以下笔记本：

> 如需查看“使用自定义指标自带评判模型”示例，请在以下环境之一中运行“使用自定义指标自带评判模型”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaltask_approach/bring_your_own_autorater_with_custom_metric.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fevaluation%2Fevaltask_approach%2Fbring_your_own_autorater_with_custom_metric.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fevaluation%2Fevaltask_approach%2Fbring_your_own_autorater_with_custom_metric.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaltask_approach/bring_your_own_autorater_with_custom_metric.ipynb)

> 如需查看自带基于计算的自定义指标的示例，请在以下任一环境中运行“自带基于计算的自定义指标”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaltask_approach/bring_your_own_computation_based_metric.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fevaluation%2Fevaltask_approach%2Fbring_your_own_computation_based_metric.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fevaluation%2Fevaltask_approach%2Fbring_your_own_computation_based_metric.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaltask_approach/bring_your_own_computation_based_metric.ipynb)

## 运行基于模型的评估，并提高速率限制和配额

对基于模型的指标的单个评估请求会导致对 Agent Platform 中的 Gemini API 发出多个底层请求，并消耗评判模型的配额。在以下应用场景中，您应设置更高的评估服务速率限制：

- **数据量增加**：如果您使用基于模型的指标处理的数据量显著增加，则可能会达到默认的每分钟请求数 (RPM) 配额。通过增加配额，您可以在不影响性能的情况下处理更大的数据量。
- **更快的评估**：如果您的应用需要更快的评估周转时间，则可能需要更高的 RPM 配额。对于时间敏感型应用或具有实时互动的应用，评估延迟可能会影响用户体验，因此这类应用尤其需要注意这一点。
- **复杂的评估任务**：更高的 RPM 配额可确保您有足够的容量来处理复杂任务或大量文本的资源密集型评估。
- **用户并发量高**：如果您预计项目中会有大量用户同时请求基于模型的评估和模型推断，那么提高模型 RPM 上限至关重要，以防止出现瓶颈并保持响应速度。

如果您使用的是 `Gemini 2.5 Flash` 或更新版本模型的默认评判模型，建议您使用[预配吞吐量](../provisioned-throughput.md)来管理配额。

如需使用新配额运行评估，请按如下方式设置 `evaluation_service_qps` 参数：

```python
from vertexai.evaluation import EvalTask

# GEMINI_RPM is the requests per minute (RPM) quota for gemini-2.0-flash-001 in your region
# Evaluation Service QPS limit is equal to (gemini-2.0-flash-001 RPM / 60 sec / default number of samples)
CUSTOM_EVAL_SERVICE_QPS_LIMIT = GEMINI_RPM / 60 / 4

eval_task = EvalTask(
    dataset=DATASET,
    metrics=[METRIC_1, METRIC_2, METRIC_3],
)

eval_result = eval_task.evaluate(
    evaluation_service_qps=CUSTOM_EVAL_SERVICE_QPS_LIMIT,
    # Specify a retry_timeout limit for a more responsive evaluation run
    # the default value is 600 (in seconds, or 10 minutes)
    retry_timeout=RETRY_TIMEOUT,
)
```

如需详细了解配额和限制，请参阅 [Gen AI Evaluation Service 配额](../quotas.md#eval-quotas)和 [Gen AI Evaluation Service API](../../reference/models/evaluation.md)。

## 后续步骤

- [查看评估结果](../view-evaluation.md)。
- 查找[基于模型的指标模板](../metrics-templates.md)。
- 试用[评估示例笔记本](../evaluation-overview.md#use_cases)。
