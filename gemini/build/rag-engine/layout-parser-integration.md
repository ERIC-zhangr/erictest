---
title: "将 Document AI 布局解析器与 RAG 引擎搭配使用"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/layout-parser-integration?hl=zh-cn
---

> Gemini Enterprise Agent Platform 上的 RAG 引擎支持 [VPC-SC 安全控制](../../models/security-controls.md)和 CMEK。不支持数据驻留和 AXT 安全控制。

本页介绍了 Document AI 布局解析器以及如何将其与 RAG 引擎搭配使用。

## Document AI

[Document AI](https://docs.cloud.google.com/document-ai?hl=zh-cn) 是一个[文档处理和文档理解平台](https://en.wikipedia.org/wiki/Document_processing)，可从文档中获取非结构化数据，并将其转换为适合存储在数据库中的字段。结构化数据更便于您理解、分析和使用数据。

Document AI 基于 Gemini Enterprise Agent Platform 中的产品构建，并利用生成式 AI 帮助您创建可伸缩的端到端云端文档处理应用。使用这些产品无需具备专业的机器学习知识。

## Document AI 布局解析器

布局解析器会从文档中提取内容元素，例如文本、表格和列表。然后，布局解析器会创建内容感知数据块，以便生成式 AI 和发现应用从中检索信息。

当用在检索和 LLM 生成中时，系统会在分块过程中考虑文档的布局，从而提高语义连贯性并减少内容中的噪声。一个数据块中的所有文本都来自同一布局实体，例如标题、子标题或列表。

如需了解布局检测功能使用的文件类型，请参阅[按文件类型进行布局检测](https://docs.cloud.google.com/document-ai/docs/layout-parse-chunk?hl=zh-cn#parser-types)。

## 在 RAG 引擎中使用布局解析器

如需在 RAG 引擎中使用布局解析器，您必须创建语料库。如需创建语料库，请执行以下操作：

1. 在 Google Cloud 控制台中，前往 **RAG 引擎**页面。

   [前往 RAG 引擎](https://console.cloud.google.com/agent-platform/rag/?hl=zh-cn)
2. 选择**创建语料库**。
3. 在**区域**字段中，选择您的区域。
4. 在**语料库名称**字段中，为语料库输入一个名称。
5. 在**说明**字段中，输入说明。
6. 在**数据**部分中，选择要将数据上传到哪个位置。
7. 展开**高级选项**部分。

  1. 在**分块策略**部分中，建议采用以下默认大小：

    - **分块大小**：1024
    - **块重叠**：256

  2. 在**布局解析器**部分中，选择 **Document AI 布局解析器**选项，该选项对于包含图片或图表的文档具有最高的准确率。

    1. 在**模型**字段中，选择您的模型。
    2. 可选：在**每分钟解析请求数上限**字段中，输入解析请求数上限。
    3. 可选：在**自定义解析提示**字段中，输入解析提示。
    4. 点击**继续**。

8. 在**配置向量存储区**页面上，执行以下操作：

  1. 在**嵌入模型**字段中，选择您的嵌入模型。
  2. 在**向量数据库**部分中，选择您的数据库。

9. 点击**创建语料库**。

### 限制

`ImportRagFiles` API 支持布局解析器，但存在以下限制：

- 输入文件大小上限（所有文件类型均为 20 MB）。
- 每个 PDF 文件的页数上限为 500。

Document AI [配额](https://docs.cloud.google.com/document-ai/quotas?hl=zh-cn)和[价格](https://cloud.google.com/document-ai/pricing?hl=zh-cn)适用。

### 启用 Document AI API

您必须为项目启用 Document AI API。如需详细了解如何启用 API，请参阅 [Service Usage 文档](https://docs.cloud.google.com/service-usage/docs/enable-disable?hl=zh-cn)。

启用 Document AI API（如果尚未启用）。

**启用 API 所需的角色**

如需启用 API，您需要拥有 `serviceusage.services.enable` 权限。如果您创建了项目，则可能已经通过 Owner 角色 (`roles/owner`) 获得了此权限。否则，您可以通过 Service Usage Admin 角色 (`roles/serviceusage.serviceUsageAdmin`) 获得此权限。[了解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

[启用 API](https://console.cloud.google.com/apis/enableflow?apiid=documentai.googleapis.com&hl=zh-cn)

### 开启布局解析器

如需开启布局解析器，请按以下步骤操作：

1. 按照[创建和管理处理器](https://docs.cloud.google.com/document-ai/docs/create-processor?hl=zh-cn)中的说明创建布局解析器。

   处理器类型名称为 `LAYOUT_PARSER_PROCESSOR`。
2. 按照[启用处理器](https://docs.cloud.google.com/document-ai/docs/create-processor?hl=zh-cn#enable-processor)中的说明启用布局解析器。

### 您的 RAG 知识库（语料库）

如果您没有 RAG 语料库，请创建一个语料库。例如，您可以参阅[创建 RAG 语料库示例](use-pinecone.md#create-rag-corpus)部分创建一个语料库。

如果您已有 RAG 语料库，那么在您[使用布局解析器导入文件](layout-parser-integration.md#importing_files_using_layout_parser)时，之前在未采用布局解析器的情况下导入的现有文件不会重新导入。如果您想使用布局解析器处理文件，请先删除这些文件。例如，您可以参阅[删除 RAG 文件示例](../../reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles/delete.md)部分删除相应文件。

### 使用布局解析器导入文件

您可以使用布局解析器导入来自各种来源的文件和文件夹。

### Python

如需了解如何安装或更新 Agent Platform SDK for Python，请参阅[安装 Agent Platform SDK for Python](../../machine-learning/python-sdk/use-python-sdk.md)。如需了解详情，请参阅 [Python API 参考文档](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest?hl=zh-cn)。

替换代码示例中使用的以下变量：

- **`PROJECT_ID`**：您的项目 ID。
- **`LOCATION`**：处理请求的区域。
- **`RAG_CORPUS_ID`**：RAG 语料库资源的 ID。
- **`GCS_URIS`**：Cloud Storage 位置列表。例如：`"gs://my-bucket1"`、`"gs://my-bucket2"`。
- **`LAYOUT_PARSER_PROCESSOR_NAME`**：所创建的布局解析器处理器的资源路径。例如：`"projects/{project}/locations/{location}/processors/{processor_id}"`。
- **`CHUNK_SIZE`**：可选：每个分块应具有的 token 数。

```python
from vertexai import rag
import vertexai

PROJECT_ID = YOUR_PROJECT_ID
corpus_name = "projects/{PROJECT_ID}/locations/us-central1/ragCorpora/{rag_corpus_id}"
paths = ["https://drive.google.com/file/123", "gs://my_bucket/my_files_dir"]  # Supports Cloud Storage and Google Drive.

# Initialize Agent Platform API once per session
vertexai.init(project=PROJECT_ID, location="LOCATION")

response = rag.import_files(
    corpus_name=corpus_name,
    paths=paths,
    transformation_config=rag.TransformationConfig(
        rag.ChunkingConfig(chunk_size=1024, chunk_overlap=256)
    ),
    import_result_sink="gs://sample-existing-folder/sample_import_result_unique.ndjson",  # Optional: This must be an existing storage bucket folder, and the filename must be unique (non-existent).
    layout_parser=rag.LayoutParserConfig(
      processor_name="projects/{PROJECT_ID}/locations/us/processors/{processor_id}/processorVersions/{processor_version_id}",
      max_parsing_requests_per_min=120,
    ),
    max_embedding_requests_per_min=900,  # Optional
)
print(f"Import response: {response}")
```

### REST

此代码示例展示了如何使用布局解析器导入 Cloud Storage 文件。如需了解更多配置选项（包括从其他来源导入文件），请参阅 [`ImportRagFilesConfig` 参考文档](../../reference/rest/v1/projects.locations.ragCorpora.ragFiles/import.md#ImportRagFilesConfig)。

在使用任何请求数据之前，请先替换代码示例中使用的以下变量：

- **`PROJECT_ID`**：您的项目 ID。
- **`LOCATION`**：处理请求的区域。
- **`RAG_CORPUS_ID`**：RAG 语料库资源的 ID。
- **`GCS_URIS`**：Cloud Storage 位置列表。例如：`"gs://my-bucket1"`、`"gs://my-bucket2"`。
- **`LAYOUT_PARSER_PROCESSOR_NAME`**：所创建的布局解析器处理器的资源路径。例如：`"projects/{project}/locations/{location}/processors/{processor_id}"`。
- **`CHUNK_SIZE`**：可选：每个分块应具有的 token 数。

```bash
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:import
```

请求 JSON 正文：

```bash
{
  "import_rag_files_config": {
    "gcs_source": {
      "uris": "GCS_URIS"
    },
    "rag_file_parsing_config": {
      "layout_parser": {
        "processor_name": "LAYOUT_PARSER_PROCESSOR_NAME"
      }
    },
    "rag_file_transformation_config": {
      "rag_file_chunking_config": {
        "fixed_length_chunking": {
          "chunk_size": CHUNK_SIZE
        }
      }
    },
  }
}
```

如需发送请求，请选择以下方式之一：

### curl

> **注意**：以下命令假定您已使用自己的用户账号通过以下方法登录 Google Cloud CLI：运行 gcloud CLI `init` 或 gcloud CLI `auth login` 命令；或者通过使用 Cloud Shell，这会自动将您登录 gcloud CLI。您可以运行 gcloud CLI `auth list` 命令来检查活跃账号。

将请求正文保存在名为 request.json 的文件中，然后运行以下命令：

```bash
curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json; charset=utf-8" \
    -d @request.json \
    "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:import"
```

### Powershell

> **注意**：以下命令假定您已使用自己的用户账号通过运行 gcloud CLI `init` 或 gcloud CLI `auth login` 命令登录 gcloud CLI。您可以运行 gcloud CLI `auth list` 命令来检查活跃账号。

将请求正文保存在名为 request.json 的文件中，然后运行以下命令：

```bash
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:import" | Select-Object -Expand Content
```

## 检索查询

当用户提问或提供问题时，RAG 中的检索组件会搜索其知识库，以查找与查询相关的信息。

如需查看根据查询文本从语料库中检索 RAG 文件的示例，请参阅[检索查询](../../reference/rest/v1beta1/projects.locations/retrieveContexts.md)。

## 预测

预测功能会使用检索到的上下文生成有依据的回答。如需查看相关示例，请参阅[生成](../../reference/rest/v1beta1/projects.locations.publishers.models/generateContent.md)。

## 后续步骤

- [RAG 引擎中的向量数据库选项](vector-db-choices.md)
- 如需了解如何导入 RAG 文件，请参阅[方法：ragFiles.import](../../reference/rest/v1/projects.locations.ragCorpora.ragFiles/import.md)
