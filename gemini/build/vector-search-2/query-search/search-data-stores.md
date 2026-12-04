---
title: "在数据存储区中搜索文档"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores?hl=zh-cn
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

代管式注入流水线会将文档和视频文件从数据存储区导入 Agent Retrieval，作为您可以使用文本查询进行搜索的[数据对象](../data-objects/data-objects.md)和[集合](../collections/collections.md)，并自动为您处理解析、分块、嵌入和索引。

> 如需查看在数据存储区中导入和搜索文档和视频的示例，请在您选择的环境中运行以下笔记本：
>
>
>
> - “Search Your Documents with SearchDocuments in Agent Retrieval”：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/embeddings/agent-retrieval-search-documents.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fembeddings%2Fagent-retrieval-search-documents.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fembeddings%2Fagent-retrieval-search-documents.ipynb&hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/embeddings/agent-retrieval-search-documents.ipynb)
> - “Search Inside Videos with Managed Video Ingestion in Agent Retrieval”：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/embeddings/agent-retrieval-video-search.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fembeddings%2Fagent-retrieval-video-search.ipynb?hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fembeddings%2Fagent-retrieval-video-search.ipynb&hl=zh-cn)
>
>    |
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/embeddings/agent-retrieval-video-search.ipynb)

## 支持的文档格式

下表列出了支持的文档文件格式和文件扩展名。

| 文档类型 | 文件扩展名 |
| --- | --- |
| HTML | `.html`，`.htm` |
| JSON | `.json` |
| PDF | `.pdf` |
| 纯文本 | `.txt` |
| Markdown | `.md` |
| Microsoft Excel | `.xlsx` |
| Microsoft 启用宏的 Excel | `.xlsm`（脚本和宏会被忽略） |
| Microsoft PowerPoint | `.pptx` |
| Microsoft Word | `.docx` |
| XML | `.xml` |

> **注意：**代管式提取要求文档具有正确的文件扩展名，如表所示。
>
> 没有字符集检测。
> 所有 UTF-8 字符均有效。不支持 UTF-16。其他字符会尽可能解码为 Latin-1，无效字节会替换为空格。UTF-8 BOM 会保留在搜索结果中。

## 支持的视频格式和编解码器

下表列出了支持的视频文件格式和文件扩展名。

| 视频格式 | 文件扩展名 |
| --- | --- |
| AVI | `.avi` |
| Matroska | `.mkv` |
| MPEG 和 MPEG-2 传输流 | `.ts`，`.m2ts` |
| MPEG-4 Part 14 | `.mp4` |
| MXF（仅限 OP1A） | `.mxf` |
| QuickTime | `.mov` |
| WebM | `.webm` |
| Windows Media (ASF) | `.wmv` |

支持以下编解码器：

- DNxHD
- DV
- H.264、H.265
- MPEG-1、MPEG-2、MPEG-4 part 2
- ProRes
- Theora
- VC-1
- VP8、VP9
- XAVC
- XDCAM

> **注意：**如需注入视频文件，视频格式必须受支持且具有相应的文件扩展名，并且视频编解码器必须受支持。如需查看受支持视频格式和视频编解码器的最新列表，请参阅[支持的输入格式](https://docs.cloud.google.com/transcoder/docs/concepts/supported-input-and-output-formats?hl=zh-cn)。

## 前提条件

在开始之前，您需要：

- Google Cloud 项目。如需了解如何创建 Google Cloud 项目，请参阅[设置项目和开发环境](../../../machine-learning/start/cloud-environment.md)。
- 一个 Cloud Storage [存储桶](https://docs.cloud.google.com/storage/docs/buckets?hl=zh-cn)，其中包含您要搜索的[文档或视频文件](https://docs.cloud.google.com/storage/docs/objects?hl=zh-cn)。
- 向存储桶项目上的服务代理 `service-<var>PROJECT_NUMBER</var>@gcp-sa-vectorsearch.iam.gserviceaccount.com` 授予的 [`roles/vectorsearch.serviceAgent`](https://docs.cloud.google.com/iam/docs/roles-permissions/vectorsearch?hl=zh-cn#vectorsearch.serviceAgent) 权限。

## 示例

本页面上的示例基于以下示例文件构建。

### curl

```bash session
PROJECT=acme-prod
LOCATION=us-east4
BASE=https://vectorsearch.googleapis.com/v1alpha
INGEST=${BASE}/projects/${PROJECT}/locations/${LOCATION}
AUTH="Authorization: Bearer $(gcloud auth print-access-token)"
```

### Python

```python
import time
import google.auth
from google.auth.transport.requests import AuthorizedSession

PROJECT = "acme-prod"          # Replace with your project ID
LOCATION = "us-east4"          # Replace with your region

credentials, _ = google.auth.default(
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)
session = AuthorizedSession(credentials)

BASE = "https://vectorsearch.googleapis.com/v1alpha"
INGEST = BASE + "/projects/" + PROJECT + "/locations/" + LOCATION

def wait(operation, poll_seconds=10):
    """Poll a long-running operation until it finishes, then return it."""
    name = operation["name"]
    while True:
        op = session.get(BASE + "/" + name).json()
        if op.get("done"):
            if "error" in op:
                raise RuntimeError(op["error"])
            return op
        meta = op.get("metadata", {})
        print("in progress:", meta)
        time.sleep(poll_seconds)
```

## 代管式提取流水线

代管式提取流水线会将文档和视频从数据存储区导入智能体检索，并为您完成设置[数据对象](../data-objects/data-objects.md)和[集合](../collections/collections.md)的大部分工作。

> **注意：**每个数据存储区仅支持一种类型的文件（文档或视频）。

您只需执行以下操作：

1. [暂存文档或视频文件](../../../index.md#stage)。
2. [创建数据存储区](../../../index.md#create-data-store)。
3. [导入视频或文档文件](../../../index.md#import)。
4. 使用文本查询[搜索](../../../index.md#search)文件。

## 1. 暂存文档或视频文件

[创建存储桶](https://docs.cloud.google.com/storage/docs/creating-buckets?hl=zh-cn)并[添加要搜索的文档或视频文件](https://docs.cloud.google.com/storage/docs/uploading-objects?hl=zh-cn)。您无需创建清单。

文档代管式提取：

- 跳过大于 200 MB 的文档文件。
- 一次最多可导入 100,000 个文档。
- 忽略 Microsoft 启用宏的 Excel (`.xlsm`) 文档文件中的宏和脚本。

视频托管提取：

- 跳过大于 600 GB 的视频文件。
- 跳过时长超过 15 小时的视频文件。对于可流式传输的视频格式，如果估计时长大于限制或无法确定，则会跳过文件。
- 一次最多可导入 100 个视频。
- 忽略没有视频流的视频文件。

> **注意：**您还可以暂存为文档和视频文件定义元数据的 [JSONL](https://jsonlines.org/)。如需了解详情，请参阅[为文件添加元数据](../../../index.md#add-metadata)。

## 2. 创建数据存储区

暂存要搜索的文件后，您需要创建一个数据存储区。
数据存储区为代管式注入流水线提供来源，并提供指定文件注入方式的配置。

代管式提取仅适用于位于 `us-east4` 或 `europe-west4` 区域的数据存储区。

如需创建数据存储区，请向 `dataStores` API 发出 `POST` 请求，并提供以下参数：

- **`data_store_id`**：要创建的数据存储区的 ID。此名称必须以小写字母开头，以小写字母或数字结尾，只能包含小写字母、数字和连字符，并且长度介于 1 到 63 个字符之间。

JSON 载荷包含托管式注入用于创建数据存储区和处理您暂存的文件的 JSON 配置设置。

JSON 载荷必须包含顶级属性 `document_type`。这会指定要从数据存储区导入的文件类型。有效值包括：

- `UNSTRUCTURED`：数据存储区包含文档文件。
  如需查看支持的格式列表，请参阅[支持的文档格式](../../../index.md#document-formats-supported)。
- `VIDEO`：数据存储区包含视频文件。
  如需查看支持的格式和编解码器列表，请参阅[支持的视频格式](../../../index.md#video-formats-supported)。

以下属性是可选的：

- `display_name`：(`STRING`) 数据存储区的显示名称。大小上限为 1024 字节。
  默认值为空字符串。
- `description`：(`STRING`) 数据存储区的说明。大小上限为 1024 字节。
  默认值为空字符串。
- `labels`：（`STRING` 数组）键值对数组。如需了解详情，请参阅[使用标签整理资源](https://docs.cloud.google.com/compute/docs/labeling-resources?hl=zh-cn)。
  默认值为空数组。
- `processing_config`：(`OBJECT`)：关于代管式提取如何处理数据存储区中的数据的配置。您可以使用 `PATCH` 请求[更新](../../../index.md#update-processing-config)此字段。如需了解省略时的默认设置，请参阅[文档数据存储区的可选设置](../../../index.md#optional-settings-document)。
- `document_metadata_schema`：(`OBJECT`)：与数据存储区中的文档关联的元数据的元数据架构。如需了解详情，请参阅[添加元数据架构](../../../index.md#add-metadata)。
  默认值为空对象（无元数据架构）。

> **注意：**托管式提取使用的嵌入模型固定为 [`gemini-embedding-2`](../../../models/embeddings/get-multimodal-embeddings.md#use-gemini)，输出维度为 768。此设置无法更改。

### 文档数据存储区的可选设置

文档数据存储区提供以下可选设置：

- `processing_config.unstructured_processing_config.segmentation_config`：(`OBJECT`)
  关于如何对文档进行分段的提取配置（搜索结果按分段而非按文档显示）。如需了解详情，请参阅[文档分块](../../../index.md#document-segmentation)。空对象会导致请求被拒绝，并显示状态 `INVALID_ARGUMENT`。如果提供，则必须包含以下*一项*：

  - `page_segmentation_config`：
    (`OBJECT`)
    此对象没有属性。
  - `chunk_segmentation_config`：(`OBJECT`) 具有以下属性：

    - `chunk_size`：(`INTEGER`) 一个片段中的词元数量上限。最小值为 300，最大值为 500。默认值为 500。
    - `include_ancestor_headings`：(`BOOL`) 为每个分块添加一系列章节标题，以提供上下文。默认值为 `false`。

- `processing_config.unstructured_processing_config.parsing_config`：(`OBJECT`) 用于指定如何解析文档的提取配置。

  空对象会导致请求被拒绝，并显示状态 `INVALID_ARGUMENT`。如果提供，则必须包含以下*一项*：

  - `layout_parsing_config`：(`OBJECT`) 将使用布局解析。此对象没有任何属性。
  - `digital_parsing_config`：
    (`OBJECT`)
    将使用数字解析。
    此对象没有任何属性。

- `processing_config.unstructured_processing_config.embedding_config.mode`：(`STRING`) 要使用的嵌入模式。例如：

  - `TEXT`：仅嵌入提取的文本。图片会被忽略。
    默认值为 `TEXT`。

您还可以向数据存储区添加元数据。如需了解详情，请参阅[为文件添加元数据](../../../index.md#add-metadata)。

#### 示例

以下示例演示了如何创建文档数据存储区。

### curl

```bash session
  curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
  "${INGEST}/dataStores?data_store_id=acme-financials" \
  -d '{
    "display_name": "Acme financial reports",
    "document_type": "UNSTRUCTURED",
    "processing_config": {
      "unstructured_processing_config": {
        "segmentation_config": {
          "chunk_segmentation_config": {
            "chunk_size": 300,
            "include_ancestor_headings": true
          }
        },
        "parsing_config": {
          "layout_parsing_config": {}
        }
      }
    }
  }'
```

### Python

```python
  op = session.post(
    INGEST + "/dataStores",
    params={"data_store_id": "acme-financials"},
    json={
        "display_name": "Acme financial reports",
        "document_type": "UNSTRUCTURED",
        "processing_config": {
            "unstructured_processing_config": {
                "segmentation_config": {
                    "chunk_segmentation_config": {
                        "chunk_size": 300,
                        "include_ancestor_headings": True,
                    }
                },
                "parsing_config": {"layout_parsing_config": {}},
            }
        },
    },
).json()

wait(op)
```

**示例响应**

```json
{
  "name": "projects/acme-prod/locations/us-east4/dataStores/acme-financials",
  "documentType": "UNSTRUCTURED",
  "state": "ACTIVE",
  "collectionName": "projects/acme-prod/locations/us-east4/collections/google-acme-financials"
}
```

### 视频数据存储区的可选设置

视频数据存储区提供以下可选设置：

- `processing_config.video_processing_config.segmentation_config`：(`OBJECT`)
  有关如何对视频进行分段的提取配置。空对象会导致请求被拒绝，并显示状态 `INVALID_ARGUMENT`。如果提供，提取配置必须包含：

  - `fixed_window_config`：(`OBJECT`) 具有以下属性：

    - `segment_duration`：(`STRING`) 片段中的秒数上限。最小值为 `5.01s`，最大值为 `80s`。默认值为 `30s`。

- `processing_config.video_processing_config.embedding_config.audio_mode`：(`STRING`) 要使用的音频模式。仅当 `document_type` 为 `VIDEO` 时受支持。
  如果未指定，则默认值为 `DISABLED`。如需了解详情，请参阅[视频音频](../../../index.md#video-audio)。
  可以是：

  - `ENABLED`：将第一个音轨与帧一起多路复用到嵌入中。
  - `DISABLED`：仅使用帧。
  - `AUDIO_MODE_UNSPECIFIED`：与 `DISABLED` 相同。

#### 示例

以下示例演示了如何创建视频数据存储区。

### curl

```bash session
  curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
  "${INGEST}/dataStores?data_store_id=acme-training-video" \
  -d '{
    "display_name": "Acme training video",
    "document_type": "VIDEO",
    "processing_config": {
      "video_processing_config": {
        "segmentation_config": {
          "fixed_window_config": {
            "segment_duration": "20s"
          }
        },
        "embedding_config": {
          "audio_mode": "ENABLED"
        }
      }
    }
  }'
```

### Python

```python
  op = session.post(
    INGEST + "/dataStores",
    params={"data_store_id": "acme-training-video"},
    json={
        "display_name": "Acme training video",
        "document_type": "VIDEO",
        "processing_config": {
            "video_processing_config": {
                "segmentation_config": {
                    "fixed_window_config": {"segment_duration": "20s"}
                },
                "embedding_config": {"audio_mode": "ENABLED"},
            }
        },
    },
  ).json()

  wait(op)
```

**示例响应**

```json
{
  "name": "projects/acme-prod/locations/us-east4/dataStores/acme-training-video",
  "documentType": "VIDEO",
  "state": "ACTIVE",
  "collectionName": "projects/acme-prod/locations/us-east4/collections/google-acme-training-video"
}
```

### 为文件添加元数据

您可以为要通过受管理的提取功能导入的文件定义元数据属性。这些属性可以从流水线创建的相应数据对象中检索，并且可用于[过滤](query.md)搜索结果。

如需定义元数据，请执行以下操作：

1. 创建一个 [JSONL](https://jsonlines.org/) 文件。扩展程序应为 `json` 或 `jsonl`。
2. 为要导入的每个文件在新行中添加一个 JSON 对象，并添加以下属性：

  - **`name`**：数据存储区中的文件名。名称的最后一部分用作针对该文件创建的数据对象的 ID。
  - **`content.gcsUri`**：Cloud Storage 中文件的 URI。
  - **`metadata.value`**：文件的元数据。元数据属性在您创建数据存储区时指定的架构中定义。如需了解详情，请参阅[添加元数据架构](../../../index.md#add-metadata-schema)。

以下示例演示了包含 `category`、`year`、`tags` 和 `issuer` 元数据属性的元数据 JSONL。

```json
{"name":"projects/acme-prod/locations/us-east4/dataStores/acme-financials/documents/q3-earnings","content":{"gcsUri":"gs://acme-docs/reports/2025-q3-earnings.pdf"},"metadata":{"value":{"category":"earnings","year":2025,"tags":["revenue"],"issuer":{"country":"US"}}}}
{"name":"projects/acme-prod/locations/us-east4/dataStores/acme-financials/documents/covenants","content":{"gcsUri":"gs://acme-docs/reports/covenant-summary.docx"},"metadata":{"value":{"category":"covenant","year":2024,"tags":["credit","debt"]}}}
```

这些属性必须与您在创建数据存储区时提供的架构相匹配。

[导入文件](../../../index.md#import)时，您将使用创建的 JSONL 文件作为输入 URI。

#### 添加元数据架构

您可以在数据存储区的 JSON 配置中的顶级 `document_metadata_schema` 属性中提供元数据架构。这会为您可以与文档关联的元数据定义一个协定，这些元数据可以按文件检索，也可以用于[过滤](query.md)搜索结果。

元数据属性必须与您在创建数据存储区时提供的架构一致。该架构严格遵循 JSON 架构草案 7。支持以下数据类型：

- `string`
- `number`
- `integer`
- `boolean`
- `object`（包括媒体资源）
- `array`

属性名称只能使用字母、数字、下划线 (`_`) 和连字符 (`-`)，并且不得以 `google`（不区分大小写）开头，这是服务写入的属性的预留前缀。

您稍后可以使用 `PATCH` 请求添加属性。架构中的属性无法移除，也无法更改其数据类型。如需了解详情，请参阅[更新处理配置](../../../index.md#update-processing-config)。

以下示例定义了一个包含 `category`、`year`、`tags` 和 `issuer` 元数据属性的元数据架构。

```json
"document_metadata_schema": {
  "schema": {
    "type": "object",
    "properties": {
      "category": {"type": "string"},
      "year":     {"type": "integer"},
      "tags":     {"type": "array", "items": {"type": "string"}},
      "issuer":   {"type": "object", "properties": {"country": {"type": "string"}}}
    }
  }
}
```

元数据对视频尤其有用。以下示例为具有 `series`、`language` 和 `year` 元数据属性的视频定义了元数据架构。

```json
"document_metadata_schema": {
  "schema": {
    "type": "object",
    "properties": {
      "series":     {"type": "string"},
      "language":   {"type": "string"},
      "year":       {"type": "integer"}
    }
  }
}
```

### 更新处理配置

创建数据存储区后，您可以使用 `PATCH` 请求更新处理配置 (`processing_config`)。

您可以更新以下属性：

- `display_name`
- `description`
- `labels`
- `document_metadata_schema`（只能添加其他属性）

正在更新的属性必须包含在 `update_mask` 查询参数中。

> **注意：**更改只会影响在更新请求之后导入或修改的文件。

以下示例演示了如何更新处理配置的 `display_name` 和 `document_metadata_schema` 属性。

### curl

```bash session
curl -X PATCH -H "${AUTH}" -H "Content-Type: application/json" \
"${INGEST}/dataStores/acme-financials?update_mask=display_name,document_metadata_schema" \
-d '{"display_name": "Acme reports",
"document_metadata_schema": {"schema": {"type": "object", "properties": {
"category": {"type": "string"}, "year": {"type": "integer"},
"region": {"type": "string"}}}}}'
```

### 文档文件分块

[创建数据存储区](../../../index.md#create-data-store)时，您可以指定代管式注入流水线应如何尝试对文档文件进行分块：

- [页面分块](../../../index.md#page-segmentation) (`processing_config.segmentation_config.page_segmentation_config`)：代管式注入会尝试按页面对文档文件进行分块。
- [分块](../../../index.md#chunk-segmentation) (`processing_config.segmentation_config.chunk_segmentation_config`)：代管式注入会将文档文件分割成单独的块。

如果未指定，则默认为分块。如果同时指定了这两者，请求会失败。

#### 页面分割

指定页面分块 (`processing_config.segmentation_config.page_segmentation_config`) 会指示代管式提取流水线按页面或页面范围对文档进行分块。如果文档不包含页面信息（例如文本文件），则会分割成大小不超过 2.5 MB 的页面。

页面分块针对文档检索进行了优化，例如在每个搜索结果中返回 PDF 或 Word 文档的应用。如需了解详情，请参阅[为 RAG 进行文档分块](https://docs.cloud.google.com/generative-ai-app-builder/docs/parse-chunk-documents?hl=zh-cn#parse-chunk-rag)。

#### 分块

指定分块分割 (`processing_config.segmentation_config.chunk_segmentation_config`) 会指示代管式提取流水线将文档分割为最多 `processing_config.segmentation_config.chunk_segmentation_config.chunk_size` 个词元的块。默认情况下，分块大小为 500 个 token（分块大小上限）。
块大小下限为 300。

大块：

- 携带更多上下文。
- 生成更少的片段。
- 可能涵盖多个与查询不匹配的主题，从而可能掩盖相关信息。

小块：

- 承载较窄的文本片段。
- 更有可能仅包含与查询匹配的信息。
- 携带的上下文较少，可能会将相关信息拆分为多个片段。

对于大多数长篇内容，500 个 token 的分块大小效果很好。较小的分块大小更适合简短、基于事实的内容，或检索紧凑、精确的文本段落。

### 视频分割

较短的片段时长（`10s` 到 `20s`）可提供更精确的时间戳和答案，当查询映射到特定时刻（例如演示步骤、幻灯片、产品镜头）时，这是正确的选择。

片段时长较长（`60s` 到 `80s`）可为每个嵌入提供更丰富的上下文，并生成更少的片段，从而减少存储和搜索的工作量。

默认值 (`30s`) 可在两者之间实现平衡。

在不重新导入的情况下，您无法在提取后更改片段时长，但可以`PATCH`数据存储区并重新导入；每个文件的文档 ID 都是稳定的，因此重新导入会替换旧片段，而不是添加到旧片段中。

### 视频音频

当 `processing_config.video_processing_config.embedding_config.audio_mode` 设置为 `ENABLED` 时，代管式提取会使用视频中的对话音频内容来生成嵌入。第一个音轨会多路复用到与其所在的视频文件相同的多模态嵌入中，如果搜索查询与对话音频或视频内容匹配，则会匹配该视频。

系统只会使用第一个音轨。如果视频有多个音轨，则其他音轨会被忽略。如果您需要使用其他音轨，请将其作为第一个音轨添加到单独的视频文件中，然后重新导入。

> **注意：**音频（如有）始终会进行转码。将 `audio_mode` 设置为 `ENABLED` 只会影响嵌入生成。

### 输入 URI

`gcs_source.input_uris` JSON 属性是一个字符串数组，用于指定代管式提取请求的输入，例如要从数据存储区导入哪些文件，或要从智能体检索中清除哪些内容。

如果未指定 `gcs_source.source_format` 或将其设置为 `SOURCE_FORMAT_UNSPECIFIED`（默认值），则输入 URI 可以是：

- 一个或多个特定 URI。
- 一个或多个[通配符模式](../../../index.md#wildcards)。
- 一个或多个文本文件。

  - 文档 ID 每行定义一个。系统会忽略空行，并从每行中剪裁掉空格。

如果 `gcs_source.source_format` 设置为 `SOURCE_FORMAT_DOCUMENT_JSON`，则输入 URI 以 JSONL 格式定义。如需了解详情，请参阅[向文档添加元数据](../../../index.md#add-metadata)。

#### 通配符

| 模式 | Matches |
| --- | --- |
| `gs://acme/files/hello_world.xyz` | 指定的文件。 |
| `gs://acme/files/*` | 直接位于 `gs://acme/files/` 中且与指定 `document_type` 匹配的所有文件。 |
| `gs://acme/files/*.xyz` | 扩展名为 `.xyz` 的每个文件。 |

通配符不具有递归性。例如，指定 `gs://acme/files/*` 不会导入 `gs://acme/files/2025/` 下的文件。通配符 `**` 的解释与 `*` 相同。您可以展平层次结构，也可以为每个级别传递一个模式来解决此问题。

如果模式不匹配，请求会失败。例如，如果您传递四个 URI，其中一个包含拼写错误，则导入操作不会继续处理其他三个 URI。在发出导入请求之前，请确保每个 URI 均正确无误。

## 3. 导入文件

流水线的下一个阶段是使用要提取的数据存储区中文件的 URI 调用 `importDocuments`。

> **警告：**`importDocuments` 调用是一项[长时间运行的操作](https://developers.google.com/workspace/drive/api/guides/long-running-operations?hl=zh-cn)，会立即返回，并在响应中包含操作名称。请等待操作完成，然后再调用 `importDocuments`。否则，调用将失败，并返回状态 `409 ABORTED` (`unable to queue the operation`)。如需了解如何监控导入作业的进度，请参阅[跟踪导入进度](../../../index.md#tracking-import-progress)。

以下示例演示了如何导入文档。

### curl

```bash session
curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
  "${INGEST}/dataStores/acme-financials:importDocuments" \
  -d '{
    "gcs_source": {
      "input_uris": ["gs://acme-docs/reports/*"]
    },
    "import_output_config": {
      "error_gcs_prefix": "gs://acme-docs/import-errors/"
    }
  }'
```

### Python

```python
op = session.post(
    INGEST + "/dataStores/acme-financials:importDocuments",
    json={
        "gcs_source": {"input_uris": ["gs://acme-docs/reports/*"]},
        "import_output_config": {
            "error_gcs_prefix": "gs://acme-docs/import-errors/"
        },
    },
).json()

result = wait(op)
print(result["metadata"]["successCount"], "imported")
# failureCount is not set on import metadata; check error files instead.
```

您可以选择导入这些文件及其元数据。如需了解详情，请参阅[向文档添加元数据](../../../index.md#add-metadata)。

以下示例演示了如何导入元数据 JSONL 文件。

### curl

```bash session
gcloud storage cp docs.jsonl gs://acme-docs/manifests/docs.jsonl
curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
  "${INGEST}/dataStores/acme-financials:importDocuments" \
  -d '{
    "gcs_source": {
      "input_uris": ["gs://acme-docs/manifests/docs.jsonl"],
      "source_format": "SOURCE_FORMAT_DOCUMENT_JSON"
    },
    "import_output_config": {
      "error_gcs_prefix": "gs://acme-docs/import-errors-json/"
    }
  }'
```

### Python

```python
op = session.post(
    INGEST + "/dataStores/acme-financials:importDocuments",
    json={
        "gcs_source": {
            "input_uris": ["gs://acme-docs/manifests/docs.jsonl"],
            "source_format": "SOURCE_FORMAT_DOCUMENT_JSON",
        },
        "import_output_config": {
            "error_gcs_prefix": "gs://acme-docs/import-errors-json/"
        },
    },
).json()

result = wait(op)
```

#### Collection 托管式提取会创建

创建数据存储区时，代管式注入会使用公共 Agent Retrieval API 在 Agent Retrieval 中创建一个集合，该集合可以像任何其他 Agent Retrieval 集合一样使用。在导入操作完成之前，集合为空。

如需了解如何查询集合，请参阅[搜索文件](../../../index.md#search)。

> **警告：**请勿修改集合架构。托管式注入流水线会向其写入数据。

以下示例展示了如何从数据存储区获取集合名称。

### curl

```bash session
curl -H "${AUTH}" "${INGEST}/dataStores/acme-financials"
```

### Python

```python
data_store = session.get(INGEST + "/dataStores/acme-financials").json()
collection_name = data_store["collectionName"]
print(collection_name)
```

以下 JSON 示例展示了典型响应。

```json
{
  "name": "projects/acme-prod/locations/us-east4/dataStores/acme-financials",
  "documentType": "UNSTRUCTURED",
  "state": "ACTIVE",
  "collectionName": "projects/acme-prod/locations/us-east4/collections/google-acme-financials"
}
```

#### 跟踪导入进度

如需跟踪导入作业的进度，请轮询操作，而不是检查存储桶的状态。响应中的 `successCount` 字段提供已成功导入的文件数量。

您可以修正错误，然后再次发出导入请求，重试导入。如需了解详情，请参阅[重新运行导入操作](../../../index.md#rerun-import)。

以下示例演示了如何轮询操作。

### curl

```bash session
curl -H "${AUTH}" "${BASE}/{OPERATION_NAME}"
```

### Python

```python
# To check once, without blocking, using the op returned by the import call:
status = session.get(BASE + "/" + op["name"]).json()
print(status.get("done"), status.get("metadata", {}))
```

以下示例演示了如何在导入操作完成后获取已导入文件的列表。

### curl

```bash session
curl -H "${AUTH}" "${INGEST}/dataStores/acme-financials/documents"
```

### Python

```python
docs = session.get(INGEST + "/dataStores/acme-financials/documents").json()
print(len(docs.get("documents", [])))
```

> **注意**：导入视频文件所需的时间预计会比导入文档文件长得多。视频会逐个片段进行转码和嵌入。请注意，计数是按文件进行的，在转码和嵌入过程中，长视频导入可能会出现停滞。

#### 重新运行导入操作

对同一存储桶运行其他导入操作时，系统只会处理已修改或添加的文件。系统会跳过已导入且未更改的文件。

> **注意：**如果文件已导入，但被重命名或移动，则会再次导入。这可能会导致文件内容在搜索结果中多次返回。如需解决此问题，请参阅[清除文件](../../../index.md#purge)。

## 搜索文件

[集合代管式提取](../../../index.md#collection)为您创建的集合与常规智能体检索集合一样。您可以[查询并过滤结果](query.md)、[重新排名](reranking.md)、[索引](../indexes/indexes.md)等。

您可以使用底层 Agent Retrieval API，也可以使用托管式提取 SearchDocuments API，后者可简化许多常见的搜索任务。如需了解详情，请参阅[使用 SearchDocuments API 搜索托管式提取数据](searchdocuments-api.md)。

> **重要提示：**您的请求应为 `task_type` 指定 `RETRIEVAL_QUERY`。您无需指定嵌入模型；服务器会从集合中读取该模型，并使用与嵌入片段相同的模型来嵌入查询文本。
> 嵌入调用会使用您的凭据运行，因此您需要对项目拥有 `roles/aiplatform.user` 权限；否则，搜索会失败，并显示 `aiplatform.endpoints.predict` 上的 `403 PERMISSION_DENIED`。

### 示例

以下示例演示了如何搜索从数据存储区导入的文件内容。

### curl

```bash session
COLLECTION=projects/${PROJECT}/locations/${LOCATION}/collections/google-acme-financials

curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
  "https://vectorsearch.googleapis.com/v1/${COLLECTION}/dataObjects:search" \
  -d '{
    "semantic_search": {
      "search_text": "what is the total revenue?",
      "search_field": "multimodal_embedding",
      "task_type": "RETRIEVAL_QUERY",
      "top_k": 10,
      "output_fields": {
        "data_fields": ["google_document_id", "google_customer_uri", "google_unstructured_details.content_snippet"]
      }
    }
  }'
```

### Python

```python
from google.cloud import vectorsearch_v1

# Create the client
search_client = vectorsearch_v1.DataObjectSearchServiceClient()

# Initialize request argument(s)
semantic_search = vectorsearch_v1.SemanticSearch(
    search_text="what is the total revenue?",
    search_field="multimodal_embedding",
    task_type=vectorsearch_v1.EmbeddingTaskType.RETRIEVAL_QUERY,
    top_k=10,
    output_fields=vectorsearch_v1.OutputFields(
        data_fields=["google_document_id", "google_customer_uri", "google_unstructured_details.content_snippet"],
    ),
)
request = vectorsearch_v1.SearchDataObjectsRequest(
    parent="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
    semantic_search=semantic_search,
)

# Make the request
response = search_client.search_data_objects(request=request)

# Handle the response
for hit in response.results:
    data = dict(hit.data_object.data)
    print(hit.distance, data["google_customer_uri"][0])
    print(data["google_unstructured_details"]["content_snippet"][:200])
```

父级是集合的 ID，而不是数据存储区的 ID。使用在[上一部分](../../../index.md#collection)中获取的集合名称。

无论数据存储区包含文档还是视频文件，`search_field` 都必须为 `multimodal_embedding`。

### 搜索结果

您必须在搜索请求中指定 `output_fields`，以指定要返回的属性。如果您未指定 `output_fields`，则系统只会返回 `distance` 和 `data_object_id`。

搜索结果可能包含以下属性：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| `google_document_id` | 字符串 | 片段所属的文档。 |
| `google_customer_uri` | 字符串数组 | 您的原始 `gs://` 引用 URI。 |
| `google_modality` | 字符串 | `UNSTRUCTURED` 或 `VIDEO`。 |
| `google_unstructured_details` | 对象 | 非结构化内容的详细信息。如果 `google_modality` 为 `VIDEO`，则为空。 |
| `google_unstructured_details.content_snippet` | 字符串 | 片段文本。 |
| `google_unstructured_details.start_page`/`end_page` | 整数 | 块的页面 span。仅在页面分割时填充，需要数字解析；在分块分割时为空。 |
| `google_video_details` | 对象 | 视频内容的详细信息。如果 `google_modality` 为 `UNSTRUCTURED`，则为空。 |
| `google_video_details.start_offset_nanos`/`end_offset_nanos` | 整数 | 视频片段的时间跨度（以纳秒为单位）。 |
| `multimodal_embedding` | 向量、密集、768 维 | 来自 `gemini-embedding-2` 的分块嵌入。 |
| `metadata` | 对象 | 从文档复制到其每个片段，不带前缀，并按声明嵌套（例如 `category` 或 `issuer.country`）。 |

对于文档文件，只有在[创建](../../../index.md#create-data-store)数据存储区时指定了[页面分割](../../../index.md#page-segmentation)，系统才会填充 `start_page` 和 `end_page`。

偏移量以纳秒为单位，并且是相对于源视频而言。除以 1,000,000,000 即可得到构建深层链接或播放器跳转所需的秒数。

`metadata` 中的属性与[导入](../../../index.md#import-data-store)期间提供的 JSON 架构相对应。

对于视频文件，来自同一视频的多个连续片段通常会与一个查询匹配。如果您希望每个场景（而不是每个片段）有一个结果，请按 `google_document_id` 对命中进行分组，并在每次运行中保留最早的 `start_offset_nanos`。

## 完全清除文件

如需从数据存储区中清除文件，请将一个或多个文本文件上传到 Cloud Storage，其中每行都包含要清除的文件的 ID。将文本文件的 URI 传递给 `purgeDocuments`。

响应不会指明哪些文件已被清除。如需验证文件是否已清除，请调用 `GetDocument`。响应将返回状态 `404`。

将 `force` 设置为 `false`，以先测试清除操作。这会将要清除的文件记录到您指定的 `error_gcs_prefix`。

清除文件后，您可以[删除包含已清除文件的数据存储区](../../../index.md#delete-data-store)。

以下示例演示了如何清除文件。

### curl

```bash session
curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
"${INGEST}/dataStores/acme:purgeDocuments" \
-d '{
  "gcs_source": {
    "input_uris": ["gs://acme/purge/purge-ids.txt"]
  },
  "purge_output_config": {
    "error_gcs_prefix": "gs://acme/purge-force-errors/"
  },
  "force": true
}'
```

### Python

```python
op = session.post(
  INGEST + "/dataStores/acme:purgeDocuments",
  json={
      "gcs_source": {
            "input_uris": ["gs://acme/purge/purge-ids.txt"],
        },
        "purge_output_config": {
            "error_gcs_prefix": "gs://acme/purge-force-errors/",
        },
        "force": True,
    },
).json()

result = wait(op)
```

## 删除数据存储区

发送包含数据存储区 URI 的 `DELETE` 请求，以删除数据存储区。如果 `force` 设置为 `true`，并且数据存储区仍包含文件，则请求将失败，状态为 `FAILED_PRECONDITION`，消息为 `DataStore deletion is not allowed because it still contains documents. Set force=true to delete the DataStore and all its Documents.`。

将 `backing_collection_deleted` 设置为 `true`，以删除导入数据存储区后创建的集合和数据对象。如果不执行此操作，集合和数据对象将保留并继续使用配额，并且任何使用相同 ID 创建新数据存储区的请求都将失败，并显示消息 `FAILED_PRECONDITION (BACKING_COLLECTION_ALREADY_EXISTS)`。

删除请求运行时，`get` 请求会返回状态 `DELETING`，并在完成后返回 `404` 错误。

以下示例演示了如何删除数据存储区。

### curl

```bash session
curl -X DELETE -H "${AUTH}" \
  "${INGEST}/dataStores/acme-financials?force=true&backing_collection_deleted=true"
```

### Python

```python
op = session.delete(
  INGEST + "/dataStores/acme-financials",
  params={"force": "true", "backing_collection_deleted": "true"},
).json()

result = wait(op)
```
