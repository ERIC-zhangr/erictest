---
title: "MCP Tools Reference: vectorsearch.googleapis.com"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/get_data_object?hl=zh-cn
---

## 工具：`get_data_object`

通过 ID 从集合中提取特定数据对象。

以下代码示例展示了如何使用 `curl` 调用 `get_data_object` MCP 工具。

| Curl 请求 |
| --- |
| ```bash curl --location 'https://vectorsearch.googleapis.com/mcp' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "get_data_object", "arguments": { // Provide these details according to the MCP tool specification. } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 输入架构

对 `get_data_object` 的请求。

### GetDataObjectRequest

| JSON 表示法 |
| --- |
| ``` { "projectId": string, "location": string, "collectionId": string, "dataObjectId": string } ``` |

| 字段 |  |
| --- | --- |
| `projectId` | `string` 必需。项目 ID 或编号。 |
| `location` | `string` 必需。集合所在的区域，例如 `us-central1`。 |
| `collectionId` | `string` 必需。包含 DataObject 的集合的 ID。 |
| `dataObjectId` | `string` 必需。DataObject ID。 |

## 输出架构

Vector Search 中的 dataObject 资源。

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
