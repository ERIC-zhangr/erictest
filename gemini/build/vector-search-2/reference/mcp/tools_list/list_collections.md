---
title: "MCP Tools Reference: vectorsearch.googleapis.com"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_collections?hl=zh-cn
---

## 工具：`list_collections`

列出给定项目和位置中可用的 Vector Search 集合。

以下代码示例展示了如何使用 `curl` 调用 `list_collections` MCP 工具。

| Curl 请求 |
| --- |
| ```bash curl --location 'https://vectorsearch.googleapis.com/mcp' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "list_collections", "arguments": { // Provide these details according to the MCP tool specification. } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 输入架构

对 `list_collections` 的请求。

### ListCollectionsRequest

| JSON 表示法 |
| --- |
| ``` { "projectId": string, "location": string, "pageSize": integer, "pageToken": string, "filter": string, "orderBy": string } ``` |

| 字段 |  |
| --- | --- |
| `projectId` | `string` 必需。项目 ID 或编号。 |
| `location` | `string` 必需。要列出集合的区域，例如 `us-central1`。 |
| `pageSize` | `integer` 可选。请求的页面大小。 服务器返回的项可能要比请求的少。如果未指定，服务器将选择合适的默认值。 |
| `pageToken` | `string` 可选。标识服务器应返回的结果页面的令牌。 |
| `filter` | `string` 可选。过滤结果。 |
| `orderBy` | `string` 可选。有关如何对结果进行排序的提示。 |

## 输出架构

对列出集合的响应消息

### ListCollectionsResponse

| JSON 表示法 |
| --- |
| ``` Collection ``` |

| 字段 |  |
| --- | --- |
| `collections[]` | `object (Collection)` 集合列表 |
| `nextPageToken` | `string` 标识服务器应返回的结果页面的令牌。 |
| `unreachable[]` | `string` 无序列表。无法到达的位置。 |

### 集合

| JSON 表示法 |
| --- |
| ``` VectorField ``` |

| 字段 |  |
| --- | --- |
| `name` | `string` 标识符。资源的名称 |
| `displayName` | `string` 可选。用户指定的集合显示名称 |
| `description` | `string` 可选。用户指定的集合说明 |
| `createTime` | `string (Timestamp format)` 仅限输出。[仅限输出] 创建时间戳 采用 RFC 3339 标准，生成的输出将始终进行 Z 规范化（即转换为 UTC 零时区格式并在末尾附加 Z），并使用 0、3、6 或 9 个小数位。不带“Z”的偏差时间也是可以接受的。示例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | `string (Timestamp format)` 仅限输出。[仅限输出] 更新时间戳 采用 RFC 3339 标准，生成的输出将始终进行 Z 规范化（即转换为 UTC 零时区格式并在末尾附加 Z），并使用 0、3、6 或 9 个小数位。不带“Z”的偏差时间也是可以接受的。示例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `labels` | `map (key: string, value: string)` 可选。标签作为键值对。 包含一系列 `"key": value` 对的对象。示例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `vectorSchema` | `map (key: string, value: object (VectorField))` 可选。向量字段的架构。只有此架构中的向量字段可供搜索。字段名称只能包含字母数字字符、下划线和连字符。 包含一系列 `"key": value` 对的对象。示例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `dataSchema` | `object (Struct format)` 可选。数据的 JSON 架构。字段名称只能包含字母数字字符、下划线和连字符。架构必须符合 [JSON 架构草稿 7](https://json-schema.org/draft-07/schema)。 |
| `encryptionSpec` | `object (EncryptionSpec)` 可选。不可变。指定集合的客户管理的加密密钥规范。如果设置，此集合以及此集合的所有子资源都将受此密钥保护。 |

### 时间戳

| JSON 表示法 |
| --- |
| ``` { "seconds": string, "nanos": integer } ``` |

| 字段 |  |
| --- | --- |
| `seconds` | `string (int64 format)` 表示世界协调时间 (UTC) 的秒数（从 Unix 纪元 1970-01-01T00:00:00Z 开始算起）。必须介于 -62135596800 到 253402300799 之间（含边界值，对应于 0001-01-01T00:00:00Z 到 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer` 秒数的非负小数部分（以纳秒为单位）。此字段是时长的纳秒部分，而不是秒的替代。对于含小数部分的负秒数，仍必须包含按时间递升的非负纳秒值。必须在 0 到 999,999,999 之间（含边界值）。 |

### LabelsEntry

| JSON 表示法 |
| --- |
| ``` { "key": string, "value": string } ``` |

| 字段 |  |
| --- | --- |
| `key` | `string` |
| `value` | `string` |

### VectorSchemaEntry

| JSON 表示法 |
| --- |
| ``` VectorField ``` |

| 字段 |  |
| --- | --- |
| `key` | `string` |
| `value` | `object (VectorField)` |

### VectorField

| JSON 表示法 |
| --- |
| ``` vector_type_config ``` |

| 字段 |  |
| --- | --- |
| 联合字段 `vector_type_config`。向量类型配置。`vector_type_config` 只能是下列其中一项： |  |
| `denseVector` | `object (DenseVectorField)` 密集向量字段。 |
| `sparseVector` | `object (SparseVectorField)` 稀疏向量字段。 |
|  |  |

### DenseVectorField

| JSON 表示法 |
| --- |
| ``` VertexEmbeddingConfig ``` |

| 字段 |  |
| --- | --- |
| `dimensions` | `integer` 向量字段的维度。 |
| `vertexEmbeddingConfig` | `object (VertexEmbeddingConfig)` 可选。用于为向量字段生成嵌入的配置。如果未指定，则必须在 DataObject 中填充嵌入字段。 |

### VertexEmbeddingConfig

| JSON 表示法 |
| --- |
| ``` EmbeddingTaskType ``` |

| 字段 |  |
| --- | --- |
| `modelId` | `string` 必需。必需：要使用的嵌入模型的 ID。如需查看支持的模型列表，请参阅 [https://cloud.google.com/vertex-ai/generative-ai/docs/learn/models#embeddings-models](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/models?hl=zh-cn#embeddings-models)。 |
| `textTemplate` | `string` 可选。模型输入的文本模板。模板必须包含对 DataObject 中至少一个字段的引用，例如：“Movie Title: {title} ---- Movie Plot: {plot}”。 使用纯文本路径时，此参数为必填项。 |
| `taskType` | `enum (EmbeddingTaskType)` 可选。可选：嵌入的任务类型。对于纯文本嵌入模型，此参数为必填项，请参阅 [https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types](../../../../../models/embeddings/task-types.md)。对于多模态嵌入模型，此参数为选填项，请参阅 [https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings#specify-task-instructions](../../../../../models/embeddings/get-multimodal-embeddings.md#specify-task-instructions) |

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

### EncryptionSpec

| JSON 表示法 |
| --- |
| ``` { "cryptoKeyName": string } ``` |

| 字段 |  |
| --- | --- |
| `cryptoKeyName` | `string` 必需。用于保护资源的 Cloud KMS 密钥的资源名称。 Cloud KMS 密钥必须与资源位于同一区域。必须采用 `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}` 格式。 |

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
