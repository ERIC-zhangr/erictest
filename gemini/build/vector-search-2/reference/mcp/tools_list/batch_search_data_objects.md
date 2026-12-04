---
title: "MCP Tools Reference: vectorsearch.googleapis.com"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/batch_search_data_objects?hl=zh-cn
---

## 工具：`batch_search_data_objects`

在单个 RPC 中对一个集合运行多个 `Search` 操作，并可选择将这些操作合并为一个排名列表。

- **主要用例：混合检索** - 并行运行语义 + 文本 + 显式 Vector Search，并将它们组合在一起，从而恢复任何单一策略都无法呈现的结果。此外，它还适用于查询扩展（将一个查询扇出为 N 个重写查询）和多字段搜索（针对不同向量字段的相同查询）。
- 如果省略 `combine`，则每次搜索的搜索结果都会在 `results[]` 中以未合并的形式返回（每次输入搜索对应一个条目）。
- `combine.ranker.rrf.weights`（组合时必需）：倒数排序融合。提供与 `searches` 的顺序匹配的 N 个权重；合理的默认设置是权重相等。
- `combine.reranker.vertexRanker`（可选；在 RRF *之后*运行）：通过 Vertex Ranking API 进行交叉编码器重新排名。RAG 和模糊自然语言查询的质量显著提升；延迟时间增加约 50-200 毫秒。指定支持的排名 `model`（例如 `semantic-ranker-fast@latest`）。`topN` 必须为正数、`<= 1000` 且 `>= combine.topK`。`textRecordSpec`（`titleTemplate`、`contentTemplate`）中的模板使用单括号字段替换（例如 `"{title}"`、`"{genre}: {content}"`）；引用的每个 `{field}` 都必须存在于集合的 `dataSchema` 中，否则 RPC 会返回 `INVALID_ARGUMENT`。
- **对于对延迟时间要求极高的路径（预算小于 100 毫秒），请选择仅使用 RRF；对于对质量要求极高的检索，请添加 Vertex Ranker。**
- **示例**（混合 RAG：语义 + 文本与 RRF 合并，然后重新排名）：

  ```yaml
  searches:
    - semanticSearch: { searchText: "<query>", searchField: "text_embedding" }
    - textSearch:     { searchText: "<query>", dataFieldNames: ["title", "content"] }
  combine:
    ranker:   { rrf: { weights: [1.0, 1.0] } }
    reranker: { vertexRanker: {
      model: "semantic-ranker-fast@latest",
      topN: 100,
      textRecordSpec: {
        query: "<query>",
        titleTemplate: "{title}",
        contentTemplate: "{genre}: {content}",
      },
    } }
    topK: 10
  ```

以下代码示例展示了如何使用 `curl` 调用 `batch_search_data_objects` MCP 工具。

| Curl 请求 |
| --- |
| ```bash curl --location 'https://vectorsearch.googleapis.com/mcp' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "batch_search_data_objects", "arguments": { // Provide these details according to the MCP tool specification. } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 输入架构

对 `batch_search_data_objects` 的请求。

### BatchSearchDataObjectsRequest

| JSON 表示法 |
| --- |
| ``` Search ``` |

| 字段 |  |
| --- | --- |
| `projectId` | `string` 必需。项目 ID 或编号。 |
| `location` | `string` 必需。集合所在的区域，例如 `us-central1`。 |
| `collectionId` | `string` 必需。要搜索的集合的 ID。 |
| `searches[]` | `object (Search)` 必需。要并行执行的搜索请求的列表。 |
| `combine` | `object (CombineResultsOptions)` 可选。用于合并批量搜索操作结果的选项。 |

### 搜索

| JSON 表示法 |
| --- |
| ``` search_type ``` |

| 字段 |  |
| --- | --- |
| 联合字段 `search_type`。要执行的搜索类型。`search_type` 只能是下列其中一项： |  |
| `vectorSearch` | `object (VectorSearch)` 基于向量的搜索。 |
| `semanticSearch` | `object (SemanticSearch)` 语义搜索。 |
| `textSearch` | `object (TextSearch)` 文本搜索操作。 |
|  |  |

### VectorSearch

| JSON 表示法 |
| --- |
| ``` OutputFields ``` |

| 字段 |  |
| --- | --- |
| `searchField` | `string` 必需。要搜索的向量字段。 |
| `filter` | `object (Struct format)` 可选。JSON 过滤表达式，例如 `{"genre": {"$eq": "sci-fi"}}`，表示为 `google.protobuf.Struct`。 空过滤条件 (`{}`) 会匹配所有数据对象。否则，过滤条件中的每个 JSON 对象都必须恰好有一个键：映射到一个运算符 (`{"price": {"$lt": 100}}`) 的字段名称，或逻辑运算符：`$and` 或 `$or`（后跟过滤条件列表），或 `$not`（后跟一个过滤条件）。字段运算符及其值：`$eq` 和 `$ne` 接受字符串、数字或布尔值；`$lt`、`$lte`、`$gt` 和 `$gte` 接受数字；`$in`、`$nin` 和 `$all` 接受字符串列表；`$exists` 接受布尔值。一个对象中的多个键（隐式 AND）和隐式等式 (`{"genre": "sci-fi"}`) 会被拒绝；请改用 `$and` 和 `$eq`。 逻辑运算符最多可以嵌套 2 层，例如 `{"$and": [{"$or": [{"a": {"$eq": 1}}, {"b": {"$eq": 2}}]}]}`。更深层的过滤条件会被拒绝，并显示 `INVALID_ARGUMENT`。 系统接受哪些过滤条件取决于搜索结果的提供方式。如果由近似最近邻 (ANN) 索引提供服务（默认情况下，当 `search_field` 上存在就绪索引时，或者通过 `search_hint.index_hint` 选择索引时），则每个过滤字段都必须在创建索引时列在 `Index.filter_fields` 中，`$or` 和 `$all` 仅在过滤条件的顶层接受，并且不支持 `$not` 和 `$exists`。并非每个不受支持的过滤条件都会被拒绝：大多数过滤条件都会生成 `INVALID_ARGUMENT`，但有些过滤条件会被静默忽略，因此请勿依赖该错误。如果 `search_field` 上没有就绪的索引，或者设置了 `search_hint.knn_hint`，则搜索由 K 最近邻 (KNN) 搜索提供，该搜索没有任何过滤条件限制。 |
| `outputFields` | `object (OutputFields)` 可选。用于指定要返回哪些字段的掩码。 |
| `searchHint` | `object (SearchHint)` 可选。设置搜索提示。如果未指定策略，服务将使用索引（如果有），否则会回退到默认的 KNN 搜索。 |
| `distanceMetric` | `enum (DistanceMetric)` 可选。用于 KNN 搜索的距离指标。如果未指定，系统将默认使用 DOT_PRODUCT。 |
| 联合字段 `vector_type`。指定要用于查询的向量类型。`vector_type` 只能是下列其中一项： |  |
| `vector` | `object (DenseVector)` 查询的密集向量。 |
| `sparseVector` | `object (SparseVector)` 查询的稀疏向量。 |
|  |  |
| 联合字段 `_top_k`。 `_top_k` 只能是下列其中一项： |  |
| `topK` | `integer` 可选。要返回的最近邻数量。 |
|  |  |

### DenseVector

| JSON 表示法 |
| --- |
| ``` { "values": [ number ] } ``` |

| 字段 |  |
| --- | --- |
| `values[]` | `number` 必需。向量的值。 |

### SparseVector

| JSON 表示法 |
| --- |
| ``` { "values": [ number ], "indices": [ integer ] } ``` |

| 字段 |  |
| --- | --- |
| `values[]` | `number` 必需。向量的值。 |
| `indices[]` | `integer` 必需。值的对应索引。 |

### 结构体

| JSON 表示法 |
| --- |
| ``` { "fields": { string: value, ... } } ``` |

| 字段 |  |
| --- | --- |
| `fields` | `map (key: string, value: value (Value format))` 动态类型值的无序映射。 包含一系列 `"key": value` 对的对象。示例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

### FieldsEntry

| JSON 表示法 |
| --- |
| ``` { "key": string, "value": value } ``` |

| 字段 |  |
| --- | --- |
| `key` | `string` |
| `value` | `value (Value format)` |

### 值

| JSON 表示法 |
| --- |
| ``` kind ``` |

| 字段 |  |
| --- | --- |
| 联合字段 `kind`。值的类型。`kind` 只能是下列其中一项： |  |
| `nullValue` | `null` 表示 JSON `null`。 |
| `numberValue` | `number` 表示 JSON 数字。不得为 `NaN`、`Infinity` 或 `-Infinity`，因为 JSON 不支持这些值。这也无法表示较大的 Int64 值，因为 JSON 格式通常不支持在其数字类型中使用这些值。 |
| `stringValue` | `string` 表示 JSON 字符串。 |
| `boolValue` | `boolean` 表示 JSON 布尔值（JSON 中的 `true` 或 `false` 字面量）。 |
| `structValue` | `object (Struct format)` 表示一个 JSON 对象。 |
| `listValue` | `array (ListValue format)` 表示 JSON 数组。 |
|  |  |

### ListValue

| JSON 表示法 |
| --- |
| ``` { "values": [ value ] } ``` |

| 字段 |  |
| --- | --- |
| `values[]` | `value (Value format)` 动态类型值的重复字段。 |

### OutputFields

| JSON 表示法 |
| --- |
| ``` { "dataFields": [ string ], "vectorFields": [ string ], "metadataFields": [ string ] } ``` |

| 字段 |  |
| --- | --- |
| `dataFields[]` | `string` 可选。要包含在输出中的数据字段。使用 `"*"` 可以包含所有数据字段。如果为空，则结果中会省略 `data`。 |
| `vectorFields[]` | `string` 可选。要包含在输出中的向量字段中的字段。使用 `"*"` 可包含所有向量字段。如果为空，则结果中会省略 `vectors`。 |
| `metadataFields[]` | `string` 可选。要包含在输出中的 DataObject 元数据字段：`create_time`、`update_time` 和 `etag`。使用 `"*"` 可以包含所有元数据字段。如果为空，则这些字段会从结果中省略。 |

### SearchHint

| JSON 表示法 |
| --- |
| ``` index_type ``` |

| 字段 |  |
| --- | --- |
| 联合字段 `index_type`。要使用的索引类型。`index_type` 只能是下列其中一项： |  |
| `knnHint` | `object (KnnHint)` 可选。如果设置，搜索将使用系统的默认 K 最近邻 (KNN) 索引引擎。 |
| `indexHint` | `object (IndexHint)` 可选。指定搜索应使用特定索引。 |
|  |  |

### IndexHint

| JSON 表示法 |
| --- |
| ``` params ``` |

| 字段 |  |
| --- | --- |
| `name` | `string` 必需。要用于搜索的索引的资源名称。索引必须位于同一项目、位置和集合中。格式：`projects/{project}/locations/{location}/collections/{collection}/indexes/{index}` |
| 联合字段 `params`。索引的参数。`params` 只能是下列其中一项： |  |
| `denseScannParams` | `object (DenseScannParams)` 可选。密集 ScaNN 参数。 |
|  |  |

### DenseScannParams

| JSON 表示法 |
| --- |
| ``` _target_recall ``` |

| 字段 |  |
| --- | --- |
| 联合字段 `_target_recall`。 `_target_recall` 只能是下列其中一项： |  |
| `targetRecall` | `number` 可选。搜索的目标召回率。必须是 [0, 1] 范围内的双精度值。虽然搜索旨在达到此召回率水平，但无法保证。 |
|  |  |

### SemanticSearch

| JSON 表示法 |
| --- |
| ``` EmbeddingTaskType ``` |

| 字段 |  |
| --- | --- |
| `searchText` | `string` 可选。查询文本，用于根据集合配置中指定的嵌入模型生成嵌入。 使用文本搜索模式时，此参数为必填项。 |
| `searchField` | `string` 必需。要搜索的向量字段。 |
| `taskType` | `enum (EmbeddingTaskType)` 可选。查询嵌入的任务类型。对于纯文本嵌入模型，必须指定此参数，请参阅 [https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types](../../../../../models/embeddings/task-types.md)。对于多模态嵌入模型，不需要指定此参数，请参阅 [https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings#specify-task-instructions](../../../../../models/embeddings/get-multimodal-embeddings.md#specify-task-instructions) |
| `outputFields` | `object (OutputFields)` 可选。要在搜索结果中返回的字段。 |
| `filter` | `object (Struct format)` 可选。JSON 过滤表达式，例如 `{"genre": {"$eq": "sci-fi"}}`，表示为 `google.protobuf.Struct`。 空过滤条件 (`{}`) 会匹配所有数据对象。否则，过滤条件中的每个 JSON 对象都必须恰好有一个键：映射到一个运算符 (`{"price": {"$lt": 100}}`) 的字段名称，或逻辑运算符：`$and` 或 `$or`（后跟过滤条件列表），或 `$not`（后跟一个过滤条件）。字段运算符及其值：`$eq` 和 `$ne` 接受字符串、数字或布尔值；`$lt`、`$lte`、`$gt` 和 `$gte` 接受数字；`$in`、`$nin` 和 `$all` 接受字符串列表；`$exists` 接受布尔值。一个对象中的多个键（隐式 AND）和隐式等式 (`{"genre": "sci-fi"}`) 会被拒绝；请改用 `$and` 和 `$eq`。 逻辑运算符最多可以嵌套 2 层，例如 `{"$and": [{"$or": [{"a": {"$eq": 1}}, {"b": {"$eq": 2}}]}]}`。更深层的过滤条件会被拒绝，并显示 `INVALID_ARGUMENT`。 系统接受哪些过滤条件取决于搜索结果的提供方式。如果由近似最近邻 (ANN) 索引提供服务（默认情况下，当 `search_field` 上存在就绪索引时，或者通过 `search_hint.index_hint` 选择索引时），则每个过滤字段都必须在创建索引时列在 `Index.filter_fields` 中，`$or` 和 `$all` 仅在过滤条件的顶层接受，并且不支持 `$not` 和 `$exists`。并非每个不受支持的过滤条件都会被拒绝：大多数过滤条件都会生成 `INVALID_ARGUMENT`，但有些过滤条件会被静默忽略，因此请勿依赖该错误。如果 `search_field` 上没有就绪的索引，或者设置了 `search_hint.knn_hint`，则搜索由 K 最近邻 (KNN) 搜索提供，该搜索没有任何过滤条件限制。 |
| `searchHint` | `object (SearchHint)` 可选。设置搜索提示。如果未指定策略，服务将使用索引（如果有），否则会回退到 KNN 搜索。 |
| 联合字段 `_top_k`。 `_top_k` 只能是下列其中一项： |  |
| `topK` | `integer` 可选。要返回的数据对象数量。 |
|  |  |

### TextSearch

| JSON 表示法 |
| --- |
| ``` OutputFields ``` |

| 字段 |  |
| --- | --- |
| `searchText` | `string` 可选。查询文本。 |
| `dataFieldNames[]` | `string` 可选。要搜索的数据字段名称。 |
| `outputFields` | `object (OutputFields)` 可选。要在搜索结果中返回的字段。 |
| `filter` | `object (Struct format)` 可选。JSON 过滤表达式，例如 `{"genre": {"$eq": "sci-fi"}}`，表示为 `google.protobuf.Struct`。 空过滤条件 (`{}`) 会匹配所有数据对象。否则，过滤条件中的每个 JSON 对象都必须恰好有一个键：映射到一个运算符 (`{"price": {"$lt": 100}}`) 的字段名称，或逻辑运算符：`$and` 或 `$or`（后跟过滤条件列表），或 `$not`（后跟一个过滤条件）。字段运算符及其值：`$eq` 和 `$ne` 接受字符串、数字或布尔值；`$lt`、`$lte`、`$gt` 和 `$gte` 接受数字；`$in`、`$nin` 和 `$all` 接受字符串列表；`$exists` 接受布尔值。一个对象中的多个键（隐式 AND）和隐式等式 (`{"genre": "sci-fi"}`) 会被拒绝；请改用 `$and` 和 `$eq`。 逻辑运算符最多可以嵌套 2 层，例如 `{"$and": [{"$or": [{"a": {"$eq": 1}}, {"b": {"$eq": 2}}]}]}`。更深层的过滤条件会被拒绝，并显示 `INVALID_ARGUMENT`。 |
| 联合字段 `_top_k`。 `_top_k` 只能是下列其中一项： |  |
| `topK` | `integer` 可选。要返回的结果的数量。 |
|  |  |

### CombineResultsOptions

| JSON 表示法 |
| --- |
| ``` Ranker ``` |

| 字段 |  |
| --- | --- |
| `ranker` | `object (Ranker)` 必需。用于合并结果的排名器。 |
| `outputFields` | `object (OutputFields)` 可选。用于指定要返回哪些字段的掩码。 |
| `topK` | `integer` 可选。要返回的结果的数量。 如果未设置，系统将使用默认值。 |

### Ranker

| JSON 表示法 |
| --- |
| ``` ranker ``` |

| 字段 |  |
| --- | --- |
| 联合字段 `ranker`。要使用的排名方法。`ranker` 只能是下列其中一项： |  |
| `rrf` | `object (ReciprocalRankFusion)` 倒数排序融合排名。 |
|  |  |
| 联合字段 `reranker`。用于对排名器合并的结果进行最终排名的重排器。`reranker` 只能是下列其中一项： |  |
| `vertexRanker` | `object (VertexRanker)` 可选。Vertex AI Ranking。 |
|  |  |

### ReciprocalRankFusion

| JSON 表示法 |
| --- |
| ``` { "weights": [ number ] } ``` |

| 字段 |  |
| --- | --- |
| `weights[]` | `number` 必需。在融合期间应用于每个搜索结果集的权重。 |

### VertexRanker

| JSON 表示法 |
| --- |
| ``` record_spec ``` |

| 字段 |  |
| --- | --- |
| `model` | `string` 必需。用于对文档进行排名的模型。如需查看可用模型的列表，请访问 [https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking#models](https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking?hl=zh-cn#models)。目前只支持 `semantic-ranker-fast@latest`。 |
| `topN` | `integer` 必需。要处理以进行排名的文档数量。 |
| 联合字段 `record_spec`。排名记录规范。必须至少设置一个记录规范。`record_spec` 只能是下列其中一项： |  |
| `textRecordSpec` | `object (TextRecordSpec)` 文本搜索的记录规范。 |
|  |  |

### TextRecordSpec

| JSON 表示法 |
| --- |
| ``` { "query": string, "titleTemplate": string, "contentTemplate": string } ``` |

| 字段 |  |
| --- | --- |
| `query` | `string` 必需。要针对其对记录进行排名和评分的查询。 |
| `titleTemplate` | `string` 可选。用于生成记录标题的模板。 |
| `contentTemplate` | `string` 可选。用于生成记录内容的模板。 |

### NullValue

表示 JSON `null`。

`NullValue` 是一个哨兵，使用仅有一个值的枚举来表示 `Value` 类型联合的 null 值。

`NullValue` 类型的字段如果包含 `0` 以外的任何值，则会被视为无效。大多数 ProtoJSON 序列化器都会发出一个 `Value`，其中 `null_value` 设置为 JSON `null`，而不管整数值如何，因此会往返于 `0` 值。

| 枚举 |  |
| --- | --- |
| `NULL_VALUE` | Null 值。 |

### DistanceMetric

向量搜索的距离指标。

| 枚举 |  |
| --- | --- |
| `DISTANCE_METRIC_UNSPECIFIED` | 默认值，未指定距离指标。 |
| `DOT_PRODUCT` | 点积距离指标。 |
| `COSINE_DISTANCE` | 余弦距离指标。 |

### EmbeddingTaskType

表示嵌入将用于的任务。

| 枚举 |  |
| --- | --- |
| `EMBEDDING_TASK_TYPE_UNSPECIFIED` | 未指定的任务类型。 |
| `RETRIEVAL_QUERY` | 在搜索/检索设置中指定给定文本是查询。 |
| `RETRIEVAL_DOCUMENT` | 指定给定文本是来自正在搜索的语料库的文档。 |
| `SEMANTIC_SIMILARITY` | 指定给定文本用于 STS。 |
| `CLASSIFICATION` | 指定将对给定文本进行分类。 |
| `CLUSTERING` | 指定嵌入用于聚类。 |
| `QUESTION_ANSWERING` | 指定嵌入用于问答。 |
| `FACT_VERIFICATION` | 指定嵌入用于事实验证。 |
| `CODE_RETRIEVAL_QUERY` | 指定嵌入用于代码检索。 |

## 输出架构

批量搜索操作的响应。

### BatchSearchDataObjectsResponse

| JSON 表示法 |
| --- |
| ``` SearchDataObjectsResponse ``` |

| 字段 |  |
| --- | --- |
| `results[]` | `object (SearchDataObjectsResponse)` 仅限输出。搜索响应列表，每个响应对应批处理中的一个请求。如果使用排名器，系统会返回一个排名结果列表。 |

### SearchDataObjectsResponse

| JSON 表示法 |
| --- |
| ``` SearchResult ``` |

| 字段 |  |
| --- | --- |
| `results[]` | `object (SearchResult)` 仅限输出。与搜索条件匹配的 dataObject 的列表。 |
| `nextPageToken` | `string` 仅限输出。用于检索下一页结果的令牌。 传递给 `pageToken` 以获取该页面。 |

### SearchResult

| JSON 表示法 |
| --- |
| ``` DataObject ``` |

| 字段 |  |
| --- | --- |
| `dataObject` | `object (DataObject)` 仅限输出。匹配的数据对象。 |
| 联合字段 `_distance`。 `_distance` 只能是下列其中一项： |  |
| `distance` | `number` 仅限输出。BatchSearchDataObjects 返回的相似度距离或排名得分。 |
|  |  |

### DataObject

| JSON 表示法 |
| --- |
| ``` Vector ``` |

| 字段 |  |
| --- | --- |
| `name` | `string` 标识符。dataObject 的完全限定资源名称。 格式：`projects/{project}/locations/{location}/collections/{collection}/dataObjects/{data_object_id}`。data_object_id 的长度必须为 1-63 个字符，并且符合 [RFC1035](https://www.ietf.org/rfc/rfc1035.txt) 的要求。 |
| `dataObjectId` | `string` 仅限输出。dataObject 的 ID。 |
| `createTime` | `string (Timestamp format)` 仅限输出。dataObject 创建时的时间戳。 采用 RFC 3339 标准，生成的输出将始终进行 Z 规范化（即转换为 UTC 零时区格式并在末尾附加 Z），并使用 0、3、6 或 9 个小数位。不带“Z”的偏差时间也是可以接受的。示例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | `string (Timestamp format)` 仅限输出。上次更新 dataObject 时的时间戳。 采用 RFC 3339 标准，生成的输出将始终进行 Z 规范化（即转换为 UTC 零时区格式并在末尾附加 Z），并使用 0、3、6 或 9 个小数位。不带“Z”的偏差时间也是可以接受的。示例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `data` | `object (Struct format)` 可选。dataObject 的数据。 |
| `vectors` | `map (key: string, value: object (Vector))` 可选。dataObject 的向量。 包含一系列 `"key": value` 对的对象。示例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `etag` | `string` 可选。dataObject 的 etag。 |

### 时间戳

| JSON 表示法 |
| --- |
| ``` { "seconds": string, "nanos": integer } ``` |

| 字段 |  |
| --- | --- |
| `seconds` | `string (int64 format)` 表示世界协调时间 (UTC) 的秒数（从 Unix 纪元 1970-01-01T00:00:00Z 开始算起）。必须介于 -62135596800 到 253402300799 之间（含边界值，对应于 0001-01-01T00:00:00Z 到 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer` 秒数的非负小数部分（以纳秒为单位）。此字段是时长的纳秒部分，而不是秒的替代。对于含小数部分的负秒数，仍必须包含按时间递升的非负纳秒值。必须在 0 到 999,999,999 之间（含边界值）。 |

### 结构体

| JSON 表示法 |
| --- |
| ``` { "fields": { string: value, ... } } ``` |

| 字段 |  |
| --- | --- |
| `fields` | `map (key: string, value: value (Value format))` 动态类型值的无序映射。 包含一系列 `"key": value` 对的对象。示例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

### FieldsEntry

| JSON 表示法 |
| --- |
| ``` { "key": string, "value": value } ``` |

| 字段 |  |
| --- | --- |
| `key` | `string` |
| `value` | `value (Value format)` |

### 值

| JSON 表示法 |
| --- |
| ``` kind ``` |

| 字段 |  |
| --- | --- |
| 联合字段 `kind`。值的类型。`kind` 只能是下列其中一项： |  |
| `nullValue` | `null` 表示 JSON `null`。 |
| `numberValue` | `number` 表示 JSON 数字。不得为 `NaN`、`Infinity` 或 `-Infinity`，因为 JSON 不支持这些值。这也无法表示较大的 Int64 值，因为 JSON 格式通常不支持在其数字类型中使用这些值。 |
| `stringValue` | `string` 表示 JSON 字符串。 |
| `boolValue` | `boolean` 表示 JSON 布尔值（JSON 中的 `true` 或 `false` 字面量）。 |
| `structValue` | `object (Struct format)` 表示一个 JSON 对象。 |
| `listValue` | `array (ListValue format)` 表示 JSON 数组。 |
|  |  |

### ListValue

| JSON 表示法 |
| --- |
| ``` { "values": [ value ] } ``` |

| 字段 |  |
| --- | --- |
| `values[]` | `value (Value format)` 动态类型值的重复字段。 |

### VectorsEntry

| JSON 表示法 |
| --- |
| ``` Vector ``` |

| 字段 |  |
| --- | --- |
| `key` | `string` |
| `value` | `object (Vector)` |

### 向量

| JSON 表示法 |
| --- |
| ``` vector_type ``` |

| 字段 |  |
| --- | --- |
| 联合字段 `vector_type`。向量的类型。`vector_type` 只能是下列其中一项： |  |
| `dense` | `object (DenseVector)` 密集向量。 |
| `sparse` | `object (SparseVector)` 稀疏向量。 |
|  |  |

### DenseVector

| JSON 表示法 |
| --- |
| ``` { "values": [ number ] } ``` |

| 字段 |  |
| --- | --- |
| `values[]` | `number` 必需。向量的值。 |

### SparseVector

| JSON 表示法 |
| --- |
| ``` { "values": [ number ], "indices": [ integer ] } ``` |

| 字段 |  |
| --- | --- |
| `values[]` | `number` 必需。向量的值。 |
| `indices[]` | `integer` 必需。值的对应索引。 |

### NullValue

表示 JSON `null`。

`NullValue` 是一个哨兵，使用仅有一个值的枚举来表示 `Value` 类型联合的 null 值。

`NullValue` 类型的字段如果包含 `0` 以外的任何值，则会被视为无效。大多数 ProtoJSON 序列化器都会发出一个 `Value`，其中 `null_value` 设置为 JSON `null`，而不管整数值如何，因此会往返于 `0` 值。

| 枚举 |  |
| --- | --- |
| `NULL_VALUE` | Null 值。 |

### 工具注释

[工具注解](https://modelcontextprotocol.io/specification/latest/schema#toolannotations)会发送到 MCP 客户端，用于描述给定工具的基本风险。大多数客户端会将这些提示视为不可信，但可用于决定何时向用户发送确认提示。

除了标题字符串之外，还定义了以下布尔值提示：

- `readOnlyHint`：如果为 true，则该工具不会修改其环境。默认值：false。
- `destructiveHint`：如果为 true，则该工具可以执行破坏性操作。如果为 false，则该工具只能执行添加操作。默认值：true。
- `idempotentHint`：如果为 true，则使用相同参数重复调用该工具不会对其环境产生额外影响。默认值：false。
- `openWorldHint`：如果为 true，则该工具可以与外部实体的“开放世界”进行交互。如果为 false，则该工具只能与内部实体交互。例如，网页搜索工具是开放世界，而记忆工具不是开放世界。

破坏性提示：❌ | 等幂性提示：✅ | 只读提示：✅ | 开放世界提示：❌
