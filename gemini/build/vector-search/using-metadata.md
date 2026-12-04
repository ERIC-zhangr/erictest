---
title: "包含元数据的向量搜索嵌入"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/using-metadata?hl=zh-cn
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

本指南提供有关向量嵌入的可选元数据的信息。借助 Vector Search，您可以为每个嵌入定义元数据。

元数据是不可过滤的任意信息，Vector Search 可以为每个嵌入存储这些信息。元数据还可以为嵌入提供有用的上下文信息，例如：

- 商品详情，例如名称、价格和图片网址。
- 文本嵌入的说明、摘要、日期和作者信息。
- 用户嵌入的用户信息。
- 地点嵌入的坐标。

## 主要功能和优势

元数据的特性和优势包括：

- **上下文随结果提供**：这些信息可直接在搜索结果中提供，无需单独查找，从而缩短延迟时间。
- **结构灵活**：元数据以 **JSON 对象**的形式提供，这使得元数据可以被定义为复杂的嵌套数据。
- **不可过滤**：向量嵌入元数据用于存储和检索不可过滤的信息，这类信息有别于 `restricts` 和 `numeric_restricts`。
- **高效更新**：通过 `update_mask` 字段，您可以指定 API 仅更新元数据，以避免重新提交嵌入向量。
- **信息解耦**：不可过滤的信息可以与可过滤的属性（例如 `restricts`）分开管理。
- **简化开发**：搜索响应中包含了与向量嵌入关联的元数据，同时降低了实现诸如显示富媒体搜索结果和执行基于上下文的后处理等功能所需的复杂性。

## 数据格式

可选的 `embedding_metadata` 字段包含一个 JSON 对象，可将丰富的、不可过滤的信息与 Vector Search 中的嵌入灵活地关联起来。通过随结果返回上下文，该字段可以简化应用；此外，它还允许使用 `upsertDatapoints` API 的 `update_mask`，实现高效的仅元数据更新。

> **注意**：您可使用 `restricts` 和 `numeric_restricts` 来过滤数据。

数据点结构示例：

```json
    {
        "id": "movie_001",
        "embedding": [0.1, 0.2, ..., 0.3],
        "sparse_embedding": {
            "values": [-0.4, 0.2, -1.3],
            "dimensions": [10, 20, 30]
        },
        "numeric_restricts": [{'namespace': 'year', 'value_int': 2022}],
        "restricts": [{'namespace': 'genre', 'allow': ['action', 'comedy']}],

        # --- New embedding_metadata field ---
        "embedding_metadata": {
            "title": "Ballet Train",
            "runtime": {
                "hours": 2,
                "minutes": 6
            },
            "review_info": {
                "review": "This movie is fun and...",
                "rotten_potatoes_rating": 76
            }
        }
        # ------------------------------------
    },
    # ... other data points
```

## 使用 `embedding_metadata` 注入数据

添加数据点时，您可以在发生以下任一操作时添加 `embedding_metadata`：

- 上传文件 (Cloud Storage)：

  - 使用 **JSON** 或 **AVRO** [格式](format-structure.md)。
    `embedding_metadata` 不支持 **CSV**。

- 使用 `upsertDatapoints` API：

  - 在 API 请求载荷中传递数据点对象（包括 `embedding_metadata`）。

> **注意**：`embedding_metadata` 的每个数据点的大小上限为 2 KB。

## 在查询期间检索 `embedding_metadata`

使用 `findNeighbors` API 执行标准最近邻搜索时，如果将 `returnFullDatapoint` 设置为 `True`，则响应中会**自动包含**每个最近邻的 `embedding_metadata` 字段。

### curl

```bash session
curl -X POST -H "Authorization: Bearer $(gcloud auth print-access-token)" \
"https://${PUBLIC_ENDPOINT_DOMAIN}/v1/projects/${PROJECT_ID}/locations/${LOCATION}/indexEndpoints/${INDEX_ENDPOINT_ID}:findNeighbors" \
-d '{deployedIndexId:"${DEPLOYED_INDEX_ID}", "queries":[{datapoint:{"featureVector":"<FEATURE_VECTOR>"}}], returnFullDatapoint:true}'
```

## 正在更新“`embedding_metadata`”

使用 `upsertDatapoints` API 和一个使用 `embedding_metadata` 值的 `update_mask` 来更新元数据。`update_mask` 字段可能还包含其他掩码值。如需了解字段掩码的用途，请参阅[更新嵌入元数据](update-rebuild-index.md#upsert-metadata)。

`update_mask` 字段有助于确保仅更新 `embedding_metadata`，从而避免重新提交 restrict 和 embedding 字段。

> **注意**：除了 `embedding_metadata` 之外，该掩码也可以在请求中包含现有的 `FieldMask` 值（例如 [all_restricts](update-rebuild-index.md#upsert-metadata)）。

以下示例演示了如何定义和更新元数据以创建定向 `IndexDatapoint`，并指定 `update_mask` 及调用 `upsertDatapoints`。

### curl

```bash session
curl -H "Content-Type: application/json" -H "Authorization: Bearer `gcloud auth print-access-token`" https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/indexes/${INDEX_ID}:upsertDatapoints \
-d '{
datapoints:[
    {
        datapoint_id: "'${DATAPOINT_ID_1}'",
        feature_vector: [...],
        embedding_metadata:{"title": "updated title", "rating": 4.5, "tags": ["updated", "reviewed"]
    }, update_mask: "embedding_metadata"}'
```
