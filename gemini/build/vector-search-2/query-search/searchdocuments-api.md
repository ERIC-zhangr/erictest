---
title: "使用 SearchDocuments API 搜索托管式注入数据"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/searchdocuments-api?hl=zh-cn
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

SearchDocuments API 提供了一个入口点，用于搜索通过代管式注入流水线导入的非结构化数据和视频数据。您无需配置嵌入字段名称、输出字段配置，也无需处理底层智能体检索基元（例如集合、数据对象和索引），即可使用该功能。

SearchDocuments API 接受查询和数据存储区，并返回文本（对于非结构化数据）和偏移量（对于视频数据）、URI 以及其他位置信息。SearchDocuments API 还允许您按文档 ID、自定义元数据以及页面或时间范围进行过滤。

下表显示了智能体检索 API 与 SearchDocuments API 之间的区别。

| 功能 | Agent Retrieval API | SearchDocuments API |
| --- | --- | --- |
| 父级 | 从数据存储区读取 `collectionName`，并将其作为 `parent` 传递 | 将数据存储区本身作为 `parent` 传递 |
| 向量字段名称 | 知道向量字段名称 (`multimodal_embedding`) | 不需要；服务会从集合中读取 |
| 任务类型 | 将 `task_type` 设置为 `RETRIEVAL_QUERY` | 不需要 |
| 输出字段 | 设置 `output_fields` 或不返回任何文本 | 默认情况下，系统会返回摘要、页码范围和来源 URI |
| 混合搜索 | 使用 `BatchSearchDataObjects` 自行连接混合搜索（语义 + 文本） | 混合搜索（语义 + 文本）会自动运行 |
| 重排序 | 手动配置重新排名 | 一个切换开关：`ranking_spec.reranking_spec.enabled` |
| 过滤 | 过滤存储的字段名称 (`category, google_unstructured_details.start_page`)，并将视频偏移量转换为纳秒 | 根据结果包含的路径进行过滤（`metadata.category, unstructured_details.page_range.start_page, video_details.start_offset`，以秒为单位） |
| 元数据 | 列出 `output_fields.data_fields` 中的每个元数据属性 | 在 `output_fields.metadata` 中命名属性，或为所有属性传递“`*`” |

## 前提条件

在开始之前，请执行以下操作：

- 使用代管式注入流水线从数据存储区导入数据。如需了解详情，请参阅[搜索数据存储区中的文档](search-data-stores.md)。

提取指南的“开始前”部分中的所有内容均适用。您需要：

- 已启用以下 API：`vectorsearch.googleapis.com`、`aiplatform.googleapis.com`
- `vectorsearch.documents.search` 权限。

  - `vectorsearch.viewer` 角色。

- （可选）如果您打算使用重新排名功能，请启用 Discovery Engine API。

## 轻松搜索

以下示例展示了如何调用 SearchDocuments 对非结构化数据执行基本文本搜索。

### curl

```bash session
PROJECT=acme-prod
LOCATION=us-east4
DATA_STORE=acme-financials
AUTH="Authorization: Bearer $(gcloud auth print-access-token)"

curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
  "https://vectorsearch.googleapis.com/v1beta/projects/${PROJECT}/locations/${LOCATION}/dataStores/${DATA_STORE}/documents:search" \
  -d '{
    "text_query": {
      "text": "covenant capping leverage at 3x"
    },
    "top_k": 10
  }'
```

### Python

```python
import google.auth
from google.auth.transport.requests import AuthorizedSession

PROJECT = "acme-prod"
LOCATION = "us-east4"
DATA_STORE = "acme-financials"

credentials, _ = google.auth.default(
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)
session = AuthorizedSession(credentials)

response = session.post(
    PARENT + "/documents:search",
    json={
        "text_query": {
            "text": "covenant capping leverage at 3x"
        },
        "top_k": 10
    },
).json()
```

以下是 JSON 响应示例。

```json
{
  "results": [
    {
      "document": {
        "name": "projects/acme-prod/locations/us-east4/dataStores/acme-financials/documents/d8a3f...",
        "content": {
          "gcsUri": "gs://my-bucket-1/my-file-1"
        }
      },
      "unstructuredDetails": {
        "contentSnippet": "The credit agreement includes a leverage covenant capping total debt to EBITDA at 3.0x...",
        "pageRange": {
          "startPage": 14,
          "endPage": 14
        }
      }
    }
  ]
}
```

每个结果都是文档的一个片段，而不是整个文档（除非文档只有一个片段）。`document.name` 字段会告知您该文档来自哪个文档，`document.content.gcs_uri` 会分享所提取文档的相关 Cloud Storage URI。如果多个片段匹配，则多个结果可以指向同一文档。

## 搜索视频数据存储区

搜索视频数据与搜索非结构化数据类似，但有以下区别：

- **每个结果都包含 `video_details`，而不是 `unstructured_details`**。
  结果是一个视频片段。其 `start_offset` 和 `end_offset` 指定了它在来源视频中的开始和结束位置。视频片段没有文本，因此没有 `content_snippet`。
- **仅运行语义搜索**。系统会将查询与片段嵌入进行匹配：帧，以及数据存储区具有 `audio_mode: ENABLED` 时的音频。不会发生关键字匹配。
- **无法重新排名**。包含 `ranking_spec.reranking_spec.enabled: true` 的请求会失败并显示 `INVALID_ARGUMENT`。

以下示例展示了如何搜索视频数据存储区。

### curl

```bash session
DATA_STORE=acme-training-video
curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
  "https://vectorsearch.googleapis.com/v1beta/projects/${PROJECT}/locations/${LOCATION}/dataStores/${DATA_STORE}/documents:search" \
  -d '{
    "text_query": {
      "text": "otters swimming underwater"
    },
    "top_k": 2
  }'
```

### Python

```python
VIDEO_PARENT = (
    "https://vectorsearch.googleapis.com/v1beta/projects/" + PROJECT
    + "/locations/" + LOCATION + "/dataStores/acme-training-video"
)
response = session.post(
    VIDEO_PARENT + "/documents:search",
    json={
        "text_query": {
            "text": "otters swimming underwater"
        },
        "top_k": 2,
    },
).json()
```

以下是 JSON 响应示例。

```json
{
  "results": [
    {
      "document": {
        "name": "projects/acme-prod/locations/us-east4/dataStores/acme-training-video/documents/animals",
        "content": {
          "gcsUri": "gs://acme-media/training/animals.mp4"
        }
      },
      "videoDetails": {
        "startOffset": "60s",
        "endOffset": "70s"
      }
    },
    {
      "document": {
        "name": "projects/acme-prod/locations/us-east4/dataStores/acme-training-video/documents/animals",
        "content": {
          "gcsUri": "gs://acme-media/training/animals.mp4"
        }
      },
      "videoDetails": {
        "startOffset": "50s",
        "endOffset": "60s"
      }
    }
  ]
}
```

在响应中，`startOffset` 和 `endOffset` 是以秒为单位的时长，带有 `s` 后缀，例如 `60s`。分数值的形式为 `57.210s`。片段时长与数据存储区的 `segment_duration` 一致，但视频的最后一个片段可以更短。

该示例显示，一个查询可以匹配同一视频的多个片段。
搜索结果通常会匹配同一视频的相邻片段，如示例中所示。如需按场景（而不是按片段）获取一个命中，请按 `document.name` 对结果进行分组。

### 跳转到结果描述的时刻

起始偏移量是相对于源文件的开头而言的。使用 `video_details.start_offset` 跳转到片段的开头。

以下示例演示了如何获取每个结果的开始和结束偏移量。

```python
for result in response.get("results", []):
    uri = result["document"]["content"]["gcsUri"]
    start_s = float(result["videoDetails"]["startOffset"].rstrip("s"))
    end_s = float(result["videoDetails"]["endOffset"].rstrip("s"))
    print(f"{uri}  {start_s:.0f}s - {end_s:.0f}s")
```

## 返回文档元数据

默认情况下，结果不包含任何元数据。将 `output_fields.metadata` 设置为您希望每个结果中包含的属性，这些属性的名称应与架构中声明的名称一致，但不带 `metadata` 前缀。传递 `*` 可返回每个声明的属性。

以下示例展示了如何返回文档元数据。

### curl

```bash session
curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
  "https://vectorsearch.googleapis.com/v1beta/projects/${PROJECT}/locations/${LOCATION}/dataStores/${DATA_STORE}/documents:search" \
  -d '{
    "text_query": {
      "text": "covenant capping leverage at 3x"
    },
    "top_k": 10,
    "output_fields": {
      "metadata": ["category", "year", "issuer.country"]
    }
  }'
```

### Python

```python
response = session.post(
    PARENT + "/documents:search",
    json={
        "text_query": {
            "text": "covenant capping leverage at 3x"
        },
        "top_k": 10,
        "output_fields": {
            "metadata": ["category", "year", "issuer.country"]
        },
    },
).json()
```

以下是 JSON 响应示例。

```json
{
  "results": [
    {
      "document": {
        "name": "projects/acme-prod/locations/us-east4/dataStores/acme-financials/documents/q3-earnings",
        "content": {
          "gcsUri": "gs://acme-docs/reports/2025-q3-earnings.pdf"
        },
        "metadata": {
          "value": {
            "category": "earnings",
            "year": 2025,
            "issuer": {"country": "US"}
          }
        }
      },
      "unstructuredDetails": {
        "contentSnippet": "The credit agreement includes a leverage covenant capping total debt to EBITDA at 3.0x...",
        "pageRange": {
          "startPage": 14,
          "endPage": 14
        }
      }
    }
  ]
}
```

响应会保持与元数据架构相同的结构（嵌套属性会以相同的嵌套结构返回）。如果属性没有值，则不会返回。如果文档不包含任何请求的属性，则不包含 `metadata` 属性。

## 按元数据、页码范围或时间范围过滤

传递 `filter`，以便仅搜索符合过滤条件的片段。

以下示例展示了如何过滤结果。

### curl

```bash session
curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
  "https://vectorsearch.googleapis.com/v1beta/projects/${PROJECT}/locations/${LOCATION}/dataStores/${DATA_STORE}/documents:search" \
  -d '{
    "text_query": {
      "text": "covenant capping leverage at 3x"
    },
    "top_k": 10,
    "filter": {
      "$and": [
        {"metadata.category": {"$eq": "earnings"}},
        {"metadata.year": {"$gte": 2024}},
        {"unstructured_details.page_range.start_page": {"$lte": 20}}
      ]
    }
  }'
```

### Python

```python
response = session.post(
    PARENT + "/documents:search",
    json={
        "text_query": {
            "text": "covenant capping leverage at 3x"
        },
        "top_k": 10,
        "filter": {
            "$and": [
                {"metadata.category": {"$eq": "earnings"}},
                {"metadata.year": {"$gte": 2024}},
                {"unstructured_details.page_range.start_page": {"$lte": 20}},
            ]
        },
    },
).json()
```

| 路径 | 数据存储区 `document_type` | 备注 |
| --- | --- | --- |
| `metadata.<property>` | 不限 | 必须在数据存储区的 `document_metadata_schema` 中声明。使用点路径为嵌套属性命名，例如 `metadata.issuer.country`。 |
| `unstructured_details.page_range.start_page`/`end_page` | `UNSTRUCTURED` | 页码范围取决于文件类型。PDF、PowerPoint 和 Excel 结果始终带有页码范围。对于 HTML、纯文本、Markdown、JSON、XML 和 Word 文件，只有在数据存储区使用 `page_segmentation_config` 进行数字解析时，系统才会设置页面范围。 |
| `video_details.start_offset`/`end_offset` | `VIDEO` | 以秒为单位。允许使用分数。 |

比较运算符包括 `$eq`、`$ne`、`$lt`、`$lte`、`$gt`、`$gte`、`$in`、`$nin`、`$all` 和 `$exists`。使用 `$and`、`$or` 和 `$not` 组合条件，最多可嵌套两个逻辑运算符（例如，在 $and 中嵌套 $or）。

每个对象都包含一个字段或一个运算符，如以下示例所示：

```json
{"metadata.year": {"$eq": 2025}}
```

省略 `$eq` 运算符（例如 `{"metadata.year": 2025}`）将导致失败。

以下示例演示了如何对数组属性进行过滤。

```json
{"metadata.tags": {"$in": ["credit", "debt"]}}
```

这会匹配包含 `credit` 或 `debt` 的文档。如果改用 `$all` 运算符，则必须同时满足这两个属性才能匹配。

请注意以下事项：

- **页码范围需要进行页面分割**。页码范围取决于文件类型。
  PDF、PowerPoint 和 Excel 结果始终带有页码范围。
  对于 HTML、纯文本、Markdown、JSON、XML 和 Word 文件，仅当数据存储区使用 `page_segmentation_config` 进行数字解析时，才会设置页面范围；否则，页面范围过滤器不会匹配任何这些文件，也不会返回任何错误。
- **可以对缺失的属性进行匹配**：`$ne` 和 `$not` 也会匹配不具有该属性的文档。添加 `{"metadata.<property>": {"$exists": true}}` 即可排除这些内容。
- **`$in` 和 `$nin` 需要字符串**。数字 `$in` 或 `$nin` 会返回 `INVALID_ARGUMENT` 以及一般消息。对于数字，请使用范围或 `$eq` 条件的 `$or`。

### 按时间范围和元数据过滤

您可以按 `video_details.start_offset` 和 `video_details.end_offset`（以秒为单位，允许使用小数）以及数据存储区声明的任何 `metadata.<property>` 进行过滤。视频数据存储区会拒绝针对网页范围路径的过滤条件。

以下示例展示了如何按视频元数据和时间范围进行过滤。

### curl

```bash session
curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
  "https://vectorsearch.googleapis.com/v1beta/projects/${PROJECT}/locations/${LOCATION}/dataStores/${DATA_STORE}/documents:search" \
  -d '{
    "text_query": {
      "text": "smartphone camera features"
    },
    "top_k": 3,
    "filter": {
      "$and": [
        {"metadata.category": {"$eq": "product"}},
        {"video_details.start_offset": {"$gte": 10}},
        {"video_details.end_offset": {"$lte": 60}}
      ]
    },
    "output_fields": {
      "metadata": ["category", "year"]
    }
  }'
```

### Python

```python
response = session.post(
    VIDEO_PARENT + "/documents:search",
    json={
        "text_query": {
            "text": "smartphone camera features"
        },
        "top_k": 3,
        "filter": {
            "$and": [
                {"metadata.category": {"$eq": "product"}},
                {"video_details.start_offset": {"$gte": 10}},
                {"video_details.end_offset": {"$lte": 60}},
            ]
        },
        "output_fields": {
            "metadata": ["category", "year"]
        },
    },
).json()
```

这将返回 `category` 为 `product` 的视频中不早于 0:10 开始且在 1:00 之前结束的片段。每个结果都包含 `category` 和 `year`：

```json
{
  "results": [
    {
      "document": {
        "name": "projects/acme-prod/locations/us-east4/dataStores/acme-training-video/documents/pixel8",
        "content": {
          "gcsUri": "gs://acme-media/training/pixel8.mp4"
        },
        "metadata": {
          "value": {
            "category": "product",
            "year": 2023
          }
        }
      },
      "videoDetails": {
        "startOffset": "30s",
        "endOffset": "40s"
      }
    },
    {
      "document": {
        "name": "projects/acme-prod/locations/us-east4/dataStores/acme-training-video/documents/pixel8",
        "content": {
          "gcsUri": "gs://acme-media/training/pixel8.mp4"
        },
        "metadata": {
          "value": {
            "category": "product",
            "year": 2023
          }
        }
      },
      "videoDetails": {
        "startOffset": "10s",
        "endOffset": "20s"
      }
    }
  ]
}
```

## 仅限特定文档

传递 `document_ids`，以便仅在特定文档中搜索。当您已经知道哪些文档相关并希望缩小搜索范围时，此方法非常有用。

### curl

```bash session
curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
  "https://vectorsearch.googleapis.com/v1beta/projects/${PROJECT}/locations/${LOCATION}/dataStores/${DATA_STORE}/documents:search" \
  -d '{
    "text_query": {
      "text": "dividend payout ratio"
    },
    "top_k": 5,
    "document_ids": [
      "d8a3f1b2c4e5f6a7b8c9d0e1f2a3b4c5",
      "da1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d"
    ]
  }'
```

### Python

```python
response = session.post(
    PARENT + "/documents:search",
    json={
        "text_query": {
            "text": "dividend payout ratio"
        },
        "top_k": 5,
        "document_ids": [
            "d8a3f1b2c4e5f6a7b8c9d0e1f2a3b4c5",
            "da1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d",
        ],
    },
).json()
```

您最多可以传递 100 个文档 ID。您可以从数据存储区中列出这些数据，如以下示例所示。

### curl

```bash session
curl -H "${AUTH}" "${INGEST}/dataStores/acme-financials/documents"
```

### Python

```python
docs = session.get(INGEST + "/dataStores/acme-financials/documents").json()
print(len(docs.get("documents", [])))
```

## 启用重新排名

> **注意**：重新排序需要为您的项目启用 Discovery Engine API。如果未启用，则调用会返回 `FAILED_PRECONDITION`。

默认情况下，结果会按 RRF 融合顺序（语义和文本搜索得分组合）返回。启用重新排名，以便使用 Vertex 排名模型 (`semantic-ranker-fast@latest`) 运行第二轮，这会提高相关性，但会增加一些延迟时间。重新排名仅适用于 `UNSTRUCTURED` 数据存储区；在 `VIDEO` 数据存储区中，请求会失败并显示 `INVALID_ARGUMENT`。

### curl

```bash session
curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
  "https://vectorsearch.googleapis.com/v1beta/projects/${PROJECT}/locations/${LOCATION}/dataStores/${DATA_STORE}/documents:search" \
  -d '{
    "text_query": {
      "text": "risk factors related to supply chain"
    },
    "top_k": 10,
    "ranking_spec": {
      "reranking_spec": {
        "enabled": true
      }
    }
  }'
```

### Python

```python
response = session.post(
    PARENT + "/documents:search",
    json={
        "text_query": {
            "text": "risk factors related to supply chain"
        },
        "top_k": 10,
        "ranking_spec": {
            "reranking_spec": {
                "enabled": True
            }
        },
    },
).json()
```

启用重新排序后，服务会在重新排序之前检索 `min(rank_oversampling_factor * top_k, 200)` 个候选结果，然后将其剪裁到指定的 `top_k`。默认过采样因子为 5，因此如果 `top_k` 为 10，则会从每种搜索类型中检索 50 个候选结果，重新排序，并返回前 10 个。

将 `rank_oversampling_factor` 添加到 `ranking_spec` 以明确控制过采样，如以下示例所示。

```json
"ranking_spec": {
  "reranking_spec": {
    "enabled": true,
    "rank_oversampling_factor": 3
  }
}
```

将 `rank_oversampling_factor` 设置为 1，以便仅对初始结果集重新排序，而不进行过采样。

> **警告：**如果排名服务暂时不可用，调用仍会成功，并且结果会按 RRF 融合顺序返回。响应中的警告会告知您已跳过重新排名。
