---
title: "对文本嵌入调优"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/embeddings?hl=zh-cn
---

本页面介绍了如何对[文本嵌入模型](../embeddings/get-text-embeddings.md)进行调优。

基础嵌入模型是基于大量文本数据集进行预训练的，可为许多任务提供强大的基准。对于需要专业知识或高度定制性能的场景，模型调优可让您使用自己的相关数据来微调模型的表示法。以下文本嵌入模型支持调优：

#### 点击即可展开支持的模型

- `text-embedding-004`
- `text-embedding-005`
- `text-multilingual-embedding-002`

文本嵌入模型支持[监督式调优](supervised-tuning.md)。监督式调优使用有标签样本，这些样本展示了您希望在推理期间从文本嵌入模型获得的输出类型。

如需详细了解模型调优，请参阅[模型调优的工作原理](../tuning.md#how_model_tuning_works)。

### 预期的质量改进

Gemini Enterprise Agent Platform 使用参数高效调优方法进行自定义。在对公共检索基准数据集执行的实验中，此方法表现出高达 41%（平均 12%）的显著质量提升。

> 如需查看获取经过调优的文本嵌入的示例，请在以下任一环境中运行“在 Agent Platform 上获取经过调优的文本嵌入”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/generative_ai/tuned_text-embeddings.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fgenerative_ai%2Ftuned_text-embeddings.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fgenerative_ai%2Ftuned_text-embeddings.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/generative_ai/tuned_text-embeddings.ipynb)

## 对嵌入模型调优的应用场景

通过对文本嵌入模型调优，您的模型可以适应特定领域或任务的嵌入。如果预训练的嵌入模型不能很好地满足您的特定需求，这将非常有用。例如，您可以针对公司的特定客户支持服务工单数据集微调嵌入模型。这有助于聊天机器人了解客户通常提出的各种客户服务问题，从而能够更有效地回答问题。如果不进行调优，模型将无法了解客户服务支持服务工单的具体细节，也不知道如何解决产品的具体问题。

## 调优工作流

Gemini Enterprise Agent Platform 上的模型调优工作流如下：

- 准备模型调整数据集。
- 将模型调优数据集上传到 Cloud Storage 存储桶。
- 为 Gemini Enterprise Agent Platform Pipelines 配置项目。
- 创建模型调优作业。
- 将调优后的模型部署到同名的 Gemini Enterprise Agent Platform 端点。
  与文本模型调优作业不同，文本嵌入调优作业不会将调优后的模型部署到 Gemini Enterprise Agent Platform 端点。

## 准备嵌入数据集

用于对嵌入模型调优的数据集包括与您希望模型执行的任务相配的数据。

### 用于对嵌入模型调优的数据集格式

训练数据集包含以下文件，这些文件需要位于 Cloud Storage 中。文件的路径在启动调优流水线时由参数定义。这三种类型的文件是**语料库文件**、**查询文件**和**标签**。只有训练标签是必需的，但您也可以提供验证和测试标签，以实现更好的控制。

- **语料库文件**：路径由参数 `corpus_path` 定义。这是一个 JSONL 文件，其中每一行都包含具有字符串值的字段 `_id`、`title` 和 `text`。`_id` 和 `text` 是必需的，而 `title` 是可选的。下面是一个示例 `corpus.jsonl` 文件：

  ```json
  {"_id": "doc1", "title": "Get an introduction to Agent Platform", "text": "Agent Studio offers a Google Cloud console tool for rapidly prototyping and testing generative AI models. Learn how you can use Agent Studio to test models using prompt samples, design and save prompts, tune a foundation model, and convert between speech and text."}
  {"_id": "doc2", "title": "Use gen AI for summarization, classification, and extraction", "text": "Learn how to create text prompts for handling any number of tasks with Agent Platform's generative AI support. Some of the most common tasks are classification, summarization, and extraction. Agent Platform's PaLM API for text lets you design prompts with flexibility in terms of their structure and format."}
  {"_id": "doc3", "title": "Custom ML training overview and documentation", "text": "Get an overview of the custom training workflow in Agent Platform, the benefits of custom training, and the various training options that are available. This page also details every step involved in the ML training workflow from preparing data to inferences."}
  {"_id": "doc4", "text": "Text embeddings are useful for clustering, information retrieval, retrieval-augmented generation (RAG), and more."}
  {"_id": "doc5", "title": "Text embedding tuning", "text": "Google's text embedding models can be tuned on Agent Platform."}
  ```
- **查询文件**：查询文件包含您的示例查询。该路径由参数 `queries_path` 定义。查询文件采用 JSONL 格式，并且与语料库文件具有相同的字段。下面是一个示例 `queries.jsonl` 文件：

  ```json
  {"_id": "query1", "text": "Does Vertex support generative AI?"}
  {"_id": "query2", "text": "What can I do with Vertex GenAI offerings?"}
  {"_id": "query3", "text": "How do I train my models using Vertex?"}
  {"_id": "query4", "text": "What is a text embedding?"}
  {"_id": "query5", "text": "Can text embedding models be tuned on Vertex?"}
  {"_id": "query6", "text": "embeddings"}
  {"_id": "query7", "text": "embeddings for rag"}
  {"_id": "query8", "text": "custom model training"}
  {"_id": "query9", "text": "Google Cloud PaLM API"}
  ```
- **训练标签**：路径由参数 `train_label_path` 定义。train_label_path 是训练标签数据位置的 Cloud Storage URI，在创建调优作业时指定。标签必须是带有标题的 TSV 文件。您的训练标签文件中必须包含一部分查询和语料库。该文件必须包含 `query-id`、`corpus-id` 和 `score` 列。`query-id` 是一个字符串，与查询文件中的 `_id` 键匹配，`corpus-id` 是一个字符串，与语料库文件中的 `_id` 匹配。`Score` 是非负整数值。如果一对查询和文档不相关，您可以将其从训练标签文件中排除，也可以将其包含在内，并将其得分设为零。任何大于零的分数都表示文档与查询相关。数字越大表示相关性越高。如果省略得分，则默认值为 1。下面是一个示例 `train_labels.tsv` 文件：

  ```text only
  query-id  corpus-id   score
  query1    doc1    1
  query2    doc2    1
  query3    doc3    2
  query3    doc5  1
  query4    doc4  1
  query4    doc5  1
  query5    doc5  2
  query6    doc4  1
  query6    doc5  1
  query7    doc4  1
  query8    doc3  1
  query9    doc2  1
  ```
- **测试标签**：可选。测试标签的格式与训练标签的格式相同，并由 `test_label_path` 参数指定。如果未提供 `test_label_path`，则测试标签将自动与训练标签拆分。
- **验证标签**：可选。验证标签的格式与训练标签的格式相同，并由 `validation_label_path` 参数指定。如果未提供 `validation_label_path`，则验证标签将自动与训练标签拆分。

### 数据集大小要求

提供的数据集文件必须满足以下限制条件：

- 查询数必须介于 9 到 10,000 之间。
- 语料库中的文档数必须介于 9 到 500,000 之间。
- 每个数据集标签文件必须至少包含 3 个查询 ID，并且在所有数据集拆分中必须至少有 9 个查询 ID。
- 标签总数必须小于 500,000。

### 为 Gemini Enterprise Agent Platform Pipelines 配置项目

使用 [Gemini Enterprise Agent Platform 流水线](../../machine-learning/pipelines/introduction.md)平台在项目中执行调优。

#### 配置权限

流水线在两个服务代理下执行训练代码。这些服务代理必须获得特定角色，才能开始使用您的项目和数据集进行训练。

> **注意**：如果您的数据集和流水线作业位于同一项目中，则这些服务账号默认可以访问您的数据集。唯一需要准备的是，向 [Compute Engine 默认服务账号](../../index.md#compute-engine-service-account)（或您的自定义服务账号）授予 Agent Platform User 角色。

##### Compute Engine 默认服务账号

```bash
PROJECT_NUMBER-compute@developer.gserviceaccount.com
```

此服务账号需要：

- 对您在 Cloud Storage 中创建的每个数据集文件的 `Storage Object Viewer` 权限。
- 对流水线的输出 Cloud Storage 目录 `PIPELINE_OUTPUT_DIRECTORY` 的 `Storage Object User` 权限。
- 对项目的 Agent Platform 用户访问权限。

您可以不使用 [Compute Engine 默认服务账号](https://docs.cloud.google.com/compute/docs/access/service-accounts?hl=zh-cn#default_service_account)，而是指定自定义服务账号。如需了解详情，请参阅[配置具有精细权限的服务账号](../../machine-learning/pipelines/configure-project.md#service-account)。

##### Gemini Enterprise Agent Platform 调优服务代理

```bash
service-PROJECT_NUMBER@gcp-sa-aiplatform-ft.iam.gserviceaccount.com
```

此服务账号需要：

- 对您在 Cloud Storage 中创建的每个数据集文件的 `Storage Object Viewer` 权限。
- 对流水线的输出 Cloud Storage 目录 `PIPELINE_OUTPUT_DIRECTORY` 的 `Storage Object User` 权限。

> **注意：**Gemini Enterprise Agent Platform Tuning [Service Agent](../../machine-learning/general/access-control.md#service-agents) 运行专有 Google 代码，不能替换为自定义服务账号。

如需详细了解如何配置 Cloud Storage 数据集权限，请参阅[为流水线工件配置 Cloud Storage 存储桶](../../machine-learning/pipelines/configure-project.md#storage)。

#### 使用加速器

调优需要 GPU 加速器。以下任一加速器都可用于文本嵌入调优流水线：

- `NVIDIA_L4`
- `NVIDIA_TESLA_A100`
- `NVIDIA_TESLA_T4`
- `NVIDIA_TESLA_V100`
- `NVIDIA_TESLA_P100`

如要启动调优作业，您选择的加速器类型和区域需要有足够的 `Restricted image training GPUs` 配额，例如 `Restricted image training Nvidia V100 GPUs per region`。如需提高项目的配额，请参阅[申请更多配额](https://docs.cloud.google.com/docs/quota_detail/view_manage?hl=zh-cn#requesting_higher_quota)。

并非每个区域都提供所有加速器。如需了解详情，请参阅[在 Gemini Enterprise Agent Platform 中使用加速器](../../resources/locations.md#accelerators)。

## 创建嵌入模型调优作业

您可以使用 Google Cloud 控制台、REST API 或客户端库创建嵌入模型调优作业。

> **提示：**您可以设置超参数（例如批次大小、学习速率乘数和输出嵌入维度）的自定义值。如需查看每个参数的文档，请参阅 [Colab 笔记本](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/2eddf4f/notebooks/official/generative_ai/tuned_text-embeddings.ipynb?hl=zh-cn#scrollTo=G1i__mAHNY9U)。

### REST

如需创建嵌入模型调优作业，请使用 [`projects.locations.pipelineJobs.create` 方法](../../reference/rest/v1/projects.locations.pipelineJobs/create.md)。

在使用任何请求数据之前，请先进行以下替换：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `PIPELINE_OUTPUT_DIRECTORY`：流水线输出工件的路径，以“gs://”开头。

HTTP 方法和网址：

```
POST https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/pipelineJobs
```

请求 JSON 正文：

```
{
  "displayName": "tune_text_embeddings_model_sample",
  "runtimeConfig": {
    "gcsOutputDirectory": "PIPELINE_OUTPUT_DIRECTORY",
    "parameterValues": {
      "corpus_path": "gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/corpus.jsonl",
      "queries_path": "gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/queries.jsonl",
      "train_label_path": "gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/train.tsv",
      "test_label_path": "gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/test.tsv",
      "base_model_version_id":"text-embedding-004",
      "task_type": "DEFAULT",
      "batch_size": "128",
      "train_steps": "1000",
      "output_dimensionality": "768",
      "learning_rate_multiplier": "1.0"
    }
  },
  "templateUri": "https://us-kfp.pkg.dev/ml-pipeline/llm-text-embedding/tune-text-embedding-model/v1.1.3"
}
```

如需发送您的请求，请展开以下选项之一：

#### curl（Linux、macOS 或 Cloud Shell）

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI，或者使用了 [Cloud Shell](https://docs.cloud.google.com/shell/docs?hl=zh-cn)，这会使您自动登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
curl -X POST \     -H "Authorization: Bearer $(gcloud auth print-access-token)" \     -H "Content-Type: application/json; charset=utf-8" \     -d @request.json \     "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/pipelineJobs"
```

#### PowerShell (Windows)

> **注意**：以下命令假定您已使用您的用户账号通过运行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 登录 `gcloud` CLI。您可以运行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list?hl=zh-cn) 来检查当前活跃的账号。

将请求正文保存在名为 `request.json` 的文件中，然后执行以下命令：

```
$cred = gcloud auth print-access-token$headers = @{ "Authorization" = "Bearer $cred" }Invoke-WebRequest `    -Method POST `    -Headers $headers `    -ContentType: "application/json; charset=utf-8" `    -InFile request.json `    -Uri "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/pipelineJobs" | Select-Object -Expand Content
```

您应该收到类似以下内容的 JSON 响应：

#### 响应

```
{
  "name": "projects/123456789012/locations/us-central1/pipelineJobs/tune-text-embedding-20231003231411",
  "displayName": "tune_text_embeddings_model_sample",
  "createTime": "2023-10-03T23:14:11.705749Z",
  "updateTime": "2023-10-03T23:14:11.705749Z",
  "pipelineSpec": { ... },
  "state": "PIPELINE_STATE_PENDING",
  "labels": {
    "vertex-ai-pipelines-run-billing-id": "1234567890123456789"
  },
  "runtimeConfig": {
    "gcsOutputDirectory": "gs://my-bucket/output-dir",
    "parameterValues": {
      "corpus_path": "gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/corpus.jsonl",
      "queries_path": "gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/queries.jsonl",
      "train_label_path": "gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/train.tsv",
      "test_label_path": "gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/test.tsv",
      "base_model_version_id": "text-embedding-004",
      "task_type": "DEFAULT",
      "batch_size": "128",
      "train_steps": "1000",
      "output_dimensionality": "768",
      "learning_rate_multiplier": "1.0"
    }
  },
  "serviceAccount": "123456789-compute@developer.gserviceaccount.com",
  "templateUri": "https://us-kfp.pkg.dev/ml-pipeline/llm-text-embedding/tune-text-embedding-model/v1.1.3"
}
```

启动流水线后，通过 **Google Cloud 控制台**跟踪调优作业的进度。

[前往 Google Cloud 控制台](https://console.cloud.google.com/agent-platform/pipelines?hl=zh-cn)

### Python

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../../machine-learning/start/client-libraries.md)中的 Python 设置说明执行操作。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```python
import os

from google.cloud import aiplatform

# TODO (Developer) set the following environment variables.
PROJECT_ID = os.getenv("PROJECT_ID")
LOCATION_ID = os.getenv("LOCATION_ID", "us-central1")
MODEL_NAME = os.getenv("MODEL_NAME", "text-embedding-004")
# A storage bucket: gs://your-bucket-name/embedding-tuning-output
OUTPUT_URI = os.getenv("OUTPUT_DIR")

TRAIN_LABEL_PATH = (
    "gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/train.tsv"
)
TEST_LABEL_PATH = (
    "gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/test.tsv"
)
CORPUS_PATH = (
    "gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/corpus.jsonl"
)
QUERIES_PATH = (
    "gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/queries.jsonl"
)

ACCELERATOR_TYPE = "NVIDIA_L4"

# Official Google Cloud KFP pipeline template URI for text embedding model tuning
EMBEDDING_TUNING_PIPELINE_URI = "https://us-kfp.pkg.dev/ml-pipeline/llm-text-embedding/tune-text-embedding-model/v1.1.3"

def tune_embedding_model() -> aiplatform.PipelineJob:
    """Tune an embedding model using the specified parameters."""

    aiplatform.init(project=PROJECT_ID, location=LOCATION_ID)

    # Configure parameters expected by the embedding tuning pipeline template
    pipeline_parameters = {
        "base_model_version_id": MODEL_NAME,
        "corpus_path": CORPUS_PATH,
        "queries_path": QUERIES_PATH,
        "train_label_path": TRAIN_LABEL_PATH,
        "test_label_path": TEST_LABEL_PATH,
        "accelerator_type": ACCELERATOR_TYPE,
    }

    # Instantiate the Vertex AI Pipeline job
    pipeline_job = aiplatform.PipelineJob(
        display_name="tune-text-embedding-model-job",
        template_path=EMBEDDING_TUNING_PIPELINE_URI,
        pipeline_root=OUTPUT_URI,
        parameter_values=pipeline_parameters,
        project=PROJECT_ID,
        location=LOCATION_ID,
    )

    pipeline_job.submit()

    print(f"Pipeline submitted successfully: {pipeline_job.resource_name}")

    return pipeline_job
```

### Java

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../../machine-learning/start/client-libraries.md)中的 Java 设置说明执行操作。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```java
import com.google.cloud.aiplatform.v1.CreatePipelineJobRequest;
import com.google.cloud.aiplatform.v1.LocationName;
import com.google.cloud.aiplatform.v1.PipelineJob;
import com.google.cloud.aiplatform.v1.PipelineJob.RuntimeConfig;
import com.google.cloud.aiplatform.v1.PipelineServiceClient;
import com.google.cloud.aiplatform.v1.PipelineServiceSettings;
import com.google.protobuf.Value;
import java.io.IOException;
import java.util.Map;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

public class EmbeddingModelTuningSample {
  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running this sample.
    String apiEndpoint = "us-central1-aiplatform.googleapis.com:443";
    String project = "PROJECT";
    String baseModelVersionId = "BASE_MODEL_VERSION_ID";
    String taskType = "DEFAULT";
    String pipelineJobDisplayName = "PIPELINE_JOB_DISPLAY_NAME";
    String outputDir = "OUTPUT_DIR";
    String queriesPath = "QUERIES_PATH";
    String corpusPath = "CORPUS_PATH";
    String trainLabelPath = "TRAIN_LABEL_PATH";
    String testLabelPath = "TEST_LABEL_PATH";
    double learningRateMultiplier = 1.0;
    int outputDimensionality = 768;
    int batchSize = 128;
    int trainSteps = 1000;

    createEmbeddingModelTuningPipelineJob(
        apiEndpoint,
        project,
        baseModelVersionId,
        taskType,
        pipelineJobDisplayName,
        outputDir,
        queriesPath,
        corpusPath,
        trainLabelPath,
        testLabelPath,
        learningRateMultiplier,
        outputDimensionality,
        batchSize,
        trainSteps);
  }

  public static PipelineJob createEmbeddingModelTuningPipelineJob(
      String apiEndpoint,
      String project,
      String baseModelVersionId,
      String taskType,
      String pipelineJobDisplayName,
      String outputDir,
      String queriesPath,
      String corpusPath,
      String trainLabelPath,
      String testLabelPath,
      double learningRateMultiplier,
      int outputDimensionality,
      int batchSize,
      int trainSteps)
      throws IOException {
    Matcher matcher = Pattern.compile("^(?<Location>\\w+-\\w+)").matcher(apiEndpoint);
    String location = matcher.matches() ? matcher.group("Location") : "us-central1";
    String templateUri =
        "https://us-kfp.pkg.dev/ml-pipeline/llm-text-embedding/tune-text-embedding-model/v1.1.4";
    PipelineServiceSettings settings =
        PipelineServiceSettings.newBuilder().setEndpoint(apiEndpoint).build();
    try (PipelineServiceClient client = PipelineServiceClient.create(settings)) {
      Map<String, Value> parameterValues =
          Map.of(
              "base_model_version_id", valueOf(baseModelVersionId),
              "task_type", valueOf(taskType),
              "queries_path", valueOf(queriesPath),
              "corpus_path", valueOf(corpusPath),
              "train_label_path", valueOf(trainLabelPath),
              "test_label_path", valueOf(testLabelPath),
              "learning_rate_multiplier", valueOf(learningRateMultiplier),
              "output_dimensionality", valueOf(outputDimensionality),
              "batch_size", valueOf(batchSize),
              "train_steps", valueOf(trainSteps));
      PipelineJob pipelineJob =
          PipelineJob.newBuilder()
              .setTemplateUri(templateUri)
              .setDisplayName(pipelineJobDisplayName)
              .setRuntimeConfig(
                  RuntimeConfig.newBuilder()
                      .setGcsOutputDirectory(outputDir)
                      .putAllParameterValues(parameterValues)
                      .build())
              .build();
      CreatePipelineJobRequest request =
          CreatePipelineJobRequest.newBuilder()
              .setParent(LocationName.of(project, location).toString())
              .setPipelineJob(pipelineJob)
              .build();
      return client.createPipelineJob(request);
    }
  }

  private static Value valueOf(String s) {
    return Value.newBuilder().setStringValue(s).build();
  }

  private static Value valueOf(int n) {
    return Value.newBuilder().setNumberValue(n).build();
  }

  private static Value valueOf(double n) {
    return Value.newBuilder().setNumberValue(n).build();
  }
}
```

### Node.js

在尝试此示例之前，请按照[《Agent Platform 快速入门：使用客户端库》](../../machine-learning/start/client-libraries.md)中的 Node.js 设置说明执行操作。

如需向 Agent Platform 进行身份验证，请设置应用默认凭据。如需了解详情，请参阅[为本地开发环境设置身份验证](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment?hl=zh-cn)。

```javascript
async function main(
  apiEndpoint,
  project,
  outputDir,
  pipelineJobDisplayName = 'embedding-customization-pipeline-sample',
  baseModelVersionId = 'text-embedding-005',
  taskType = 'DEFAULT',
  corpusPath = 'gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/corpus.jsonl',
  queriesPath = 'gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/queries.jsonl',
  trainLabelPath = 'gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/train.tsv',
  testLabelPath = 'gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/test.tsv',
  outputDimensionality = 768,
  learningRateMultiplier = 1.0,
  batchSize = 128,
  trainSteps = 1000
) {
  const aiplatform = require('@google-cloud/aiplatform');
  const {PipelineServiceClient} = aiplatform.v1;
  const {helpers} = aiplatform; // helps construct protobuf.Value objects.

  const client = new PipelineServiceClient({apiEndpoint});
  const match = apiEndpoint.match(/(?<L>\w+-\w+)/);
  const location = match ? match.groups.L : 'us-central1';
  const parent = `projects/${project}/locations/${location}`;
  const params = {
    base_model_version_id: baseModelVersionId,
    task_type: taskType,
    queries_path: queriesPath,
    corpus_path: corpusPath,
    train_label_path: trainLabelPath,
    test_label_path: testLabelPath,
    batch_size: batchSize,
    train_steps: trainSteps,
    output_dimensionality: outputDimensionality,
    learning_rate_multiplier: learningRateMultiplier,
  };
  const runtimeConfig = {
    gcsOutputDirectory: outputDir,
    parameterValues: Object.fromEntries(
      Object.entries(params).map(([k, v]) => [k, helpers.toValue(v)])
    ),
  };
  const pipelineJob = {
    templateUri:
      'https://us-kfp.pkg.dev/ml-pipeline/llm-text-embedding/tune-text-embedding-model/v1.1.4',
    displayName: pipelineJobDisplayName,
    runtimeConfig,
  };
  async function createTuneJob() {
    const [response] = await client.createPipelineJob({parent, pipelineJob});
    console.log(`job_name: ${response.name}`);
    console.log(`job_state: ${response.state}`);
  }

  await createTuneJob();
}
```

### 控制台

如需使用 Google Cloud 控制台调优文本嵌入模型，您可以按照以下步骤启动自定义流水线：

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往 **Gemini Enterprise Agent Platform 流水线**页面。

   [前往 Gemini Enterprise Agent Platform Pipelines](https://console.cloud.google.com/agent-platform/pipelines/runs?hl=zh-cn)
2. 点击**创建运行作业**以打开**创建流水线运行作业**窗格。
3. 点击**从现有流水线中选择**，然后输入以下详细信息：

  1. 从**选择资源**下拉列表中选择“ml-pipeline”。
  2. 从**仓库**下拉列表中选择“llm-text-embedding”。
  3. 从**流水线或组件**下拉列表中选择“tune-text-embedding-model”。
  4. 从**版本**下拉列表中选择标记为“v1.1.3”的版本。

4. 指定**运行名称**以唯一标识流水线运行。
5. 在**区域**下拉列表中，选择要创建流水线运行的区域，该区域将与您创建调优模型的区域相同。
6. 点击**继续**。此时会显示**运行时配置**窗格。
7. 在 **Cloud Storage 位置**下，点击**浏览**以选择用于存储流水线输出工件的 Cloud Storage 存储桶，然后点击**选择**。
8. 在**流水线参数**下，指定用于调优流水线的参数。三个必需参数 `corpus_path`、`queries_path` 和 `train_label_path`，其格式如[准备嵌入数据集](../../index.md#prepare-tuning)中所述。如需详细了解每个参数，请参阅本部分的“REST”标签页。
9. 点击**提交**以创建流水线运行。

### 其他支持的功能

文本嵌入调优支持 [VPC Service Controls](../../machine-learning/general/vpc-service-controls.md)，并且可以配置为在虚拟私有云 (VPC) 中运行，方法是在创建 [`PipelineJob`](../../reference/rest/v1/projects.locations.pipelineJobs.md) 时传递 `network` 参数。

如需使用[客户管理的加密密钥 (CMEK)](../../machine-learning/general/cmek.md)，请将密钥传递给 `parameterValues.encryption_spec_key_name` 流水线参数，*以及* `encryptionSpec.kmsKeyName` 参数（在创建 [`PipelineJob`](../../reference/rest/v1/projects.locations.pipelineJobs.md) 时）。

## 使用调优后的模型

### 在 Model Registry 中查看经过调优的模型

调优作业完成后，调优后的模型不会自动部署到端点。它将作为 Model Registry 中的模型资源提供。您可以使用Google Cloud 控制台查看当前项目中的模型列表，包括已调优的模型。

如需在 Google Cloud 控制台中查看调优的模型，请前往 **Gemini Enterprise Agent Platform Model Registry** 页面。

[前往 Gemini Enterprise Agent Platform Model Registry](https://console.cloud.google.com/agent-platform/models?hl=zh-cn)

### 部署模型

对嵌入模型调优后，您需要部署模型资源。如需部署调优后的嵌入模型，请参阅[将模型部署到端点](../../machine-learning/general/deployment.md)。

与基础模型不同，调优后的文本嵌入模型由用户管理。这包括管理机器类型和加速器等服务资源。为防止在推理期间出现内存不足错误，建议您使用 `NVIDIA_TESLA_A100` GPU 类型进行部署，该类型可支持任何输入长度大小不超过 5 的批量大小。

调整后的模型支持多达 3072 个token，并且可以截取更长的输入。

### 使用已部署的模型获取推理结果

部署经过调优的模型后，您可以使用以下命令之一向调优后的模型端点发出请求。

#### 调优后的 `textembedding-gecko@001` 模型的 curl 命令示例

如需使用 `textembedding-gecko@001` 的调优版本获取推理结果，请使用以下示例 curl 命令。

```json
PROJECT_ID=PROJECT_ID
LOCATION=LOCATION
ENDPOINT_URI=https://${LOCATION}-aiplatform.googleapis.com
MODEL_ENDPOINT=TUNED_MODEL_ENDPOINT_ID

curl -X POST -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json"  \
    ${ENDPOINT_URI}/v1/projects/${PROJECT_ID}/locations/${LOCATION}/endpoints/${MODEL_ENDPOINT}:predict \
    -d '{
  "instances": [
    {
      "content": "Dining in New York City"
    },
    {
      "content": "Best resorts on the east coast"
    }
  ]
}'
```

#### 非 `textembedding-gecko@001` 模型的 curl 命令示例

其他模型的调优后版本（例如 `textembedding-gecko@003` 和 `textembedding-gecko-multilingual@001`）还需要另外两个输入：`task_type` 和 `title`。如需详细了解这些参数，请参阅 [curl 命令](../embeddings/get-text-embeddings.md#api_changes_to_models_released_in_or_after_august_2023)。

> **注意：**每个请求都需要 `task_type` 和 `title`。如需使用默认行为，请设置 `task_type="DEFAULT"` 和 `title=""`。

```json
PROJECT_ID=PROJECT_ID
LOCATION=LOCATION
ENDPOINT_URI=https://${LOCATION}-aiplatform.googleapis.com
MODEL_ENDPOINT=TUNED_MODEL_ENDPOINT_ID

curl -X POST -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json"  \
    ${ENDPOINT_URI}/v1/projects/${PROJECT_ID}/locations/${LOCATION}/endpoints/${MODEL_ENDPOINT}:predict \
    -d '{
  "instances": [
    {
      "content": "Dining in New York City",
      "task_type": "DEFAULT",
      "title": ""
    },
    {
      "content": "There are many resorts to choose from on the East coast...",
      "task_type": "RETRIEVAL_DOCUMENT",
      "title": "East Coast Resorts"
    }
  ]
}'
```

#### 输出示例

发送到已部署的调优模型的推理请求的输出格式与发送到文本嵌入 API 的请求的输出格式不同。

```json
{
 "predictions": [
   [ ... ],
   [ ... ],
   ...
 ],
 "deployedModelId": "...",
 "model": "projects/.../locations/.../models/...",
 "modelDisplayName": "tuned-text-embedding-model",
 "modelVersionId": "1"
}
```

## 后续步骤

- 如需获取嵌入的批量推理结果，请参阅[获取批量文本嵌入推理结果](../embeddings/batch-prediction-genai-embeddings.md)
- 如需详细了解多模态嵌入，请参阅[获取多模态嵌入](../embeddings/get-multimodal-embeddings.md)
- 如需了解纯文本用例（基于文本的语义搜索、聚类、长文档分析以及其他文本检索或问答用例），请参阅[获取文本嵌入](../embeddings/get-text-embeddings.md)。
