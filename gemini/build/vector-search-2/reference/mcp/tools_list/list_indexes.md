---
title: "MCP Tools Reference: vectorsearch.googleapis.com"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/mcp/tools_list/list_indexes?hl=zh-cn
---

## 工具：`list_indexes`

列出特定集合中的所有索引。

以下代码示例展示了如何使用 `curl` 调用 `list_indexes` MCP 工具。

| Curl 请求 |
| --- |
| ```bash curl --location 'https://vectorsearch.googleapis.com/mcp' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "list_indexes", "arguments": { // Provide these details according to the MCP tool specification. } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 输入架构

对 `list_indexes` 的请求。

### ListIndexesRequest

| JSON 表示法 |
| --- |
| ``` { "projectId": string, "location": string, "collectionId": string, "pageSize": integer, "pageToken": string, "filter": string, "orderBy": string } ``` |

| 字段 |  |
| --- | --- |
| `projectId` | `string` 必需。项目 ID 或编号。 |
| `location` | `string` 必需。集合所在的区域，例如 `us-central1`。 |
| `collectionId` | `string` 必需。要列出索引的集合的 ID。 |
| `pageSize` | `integer` 可选。请求的页面大小。 服务器返回的项可能要比请求的少。如果未指定，服务器将选择合适的默认值。 |
| `pageToken` | `string` 可选。标识服务器应返回的结果页面的令牌。 |
| `filter` | `string` 可选。过滤结果。 |
| `orderBy` | `string` 可选。有关如何对结果进行排序的提示。 |

## 输出架构

对列出索引的响应消息

### ListIndexesResponse

| JSON 表示法 |
| --- |
| ``` Index ``` |

| 字段 |  |
| --- | --- |
| `indexes[]` | `object (Index)` 索引列表 |
| `nextPageToken` | `string` 标识服务器应返回的结果页面的令牌。 |

### 索引

| JSON 表示法 |
| --- |
| ``` DistanceMetric ``` |

| 字段 |  |
| --- | --- |
| `name` | `string` 标识符。资源的名称 |
| `displayName` | `string` 可选。用户指定的索引显示名称 |
| `description` | `string` 可选。用户指定的索引说明 |
| `labels` | `map (key: string, value: string)` 可选。标签作为键值对。 包含一系列 `"key": value` 对的对象。示例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `createTime` | `string (Timestamp format)` 仅限输出。[仅限输出] 创建时间戳 采用 RFC 3339 标准，生成的输出将始终进行 Z 规范化（即转换为 UTC 零时区格式并在末尾附加 Z），并使用 0、3、6 或 9 个小数位。不带“Z”的偏差时间也是可以接受的。示例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | `string (Timestamp format)` 仅限输出。[仅限输出] 更新时间戳 采用 RFC 3339 标准，生成的输出将始终进行 Z 规范化（即转换为 UTC 零时区格式并在末尾附加 Z），并使用 0、3、6 或 9 个小数位。不带“Z”的偏差时间也是可以接受的。示例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `distanceMetric` | `enum (DistanceMetric)` 可选。用于索引编制的距离指标。如果未指定，则默认为 DOT_PRODUCT。 |
| `indexField` | `string` 必需。要编入索引的集合架构字段。 |
| `filterFields[]` | `string` 可选。要推送到索引中以实现快速 ANN 内嵌过滤的字段。 |
| `storeFields[]` | `string` 可选。要推送到索引中以启用内嵌数据检索的字段。 |
| 联合字段 `infra_type`。索引的基础设施类型。`infra_type` 只能是下列其中一项： |  |
| `dedicatedInfrastructure` | `object (DedicatedInfrastructure)` 可选。索引的专用基础设施。 |
|  |  |
| 联合字段 `index_type`。索引的类型。`index_type` 只能是下列其中一项： |  |
| `denseScann` | `object (DenseScannIndex)` 可选。密集 ScaNN 索引。 |
|  |  |

### DedicatedInfrastructure

| JSON 表示法 |
| --- |
| ``` AutoscalingSpec ``` |

| 字段 |  |
| --- | --- |
| `autoscalingSpec` | `object (AutoscalingSpec)` 可选。自动扩缩规范。 |
| 联合字段 `_mode`。 `_mode` 只能是下列其中一项： |  |
| `mode` | `enum (Mode)` 可选。专用基础设施的模式。 |
|  |  |

### AutoscalingSpec

| JSON 表示法 |
| --- |
| ``` { "minReplicaCount": integer, "maxReplicaCount": integer } ``` |

| 字段 |  |
| --- | --- |
| `minReplicaCount` | `integer` 可选。副本数下限。如果未设置或设置为 `0`，则默认为 `2`。必须大于等于 `1` 且小于等于 `1000`。 |
| `maxReplicaCount` | `integer` 可选。副本数上限。必须大于等于 `min_replica_count` 且小于等于 `1000`。对于 v1beta 版本，如果未设置或设置为 `0`，则默认为 `min_replica_count` 和 `5` 中的较大者。对于所有其他版本，如果未设置或设置为 `0`，则默认设置为 `min_replica_count` 和 `2` 中的较大值。 |

### DenseScannIndex

| JSON 表示法 |
| --- |
| ``` FeatureNormType ``` |

| 字段 |  |
| --- | --- |
| `featureNormType` | `enum (FeatureNormType)` 可选。特征归一化类型。 |

### LabelsEntry

| JSON 表示法 |
| --- |
| ``` { "key": string, "value": string } ``` |

| 字段 |  |
| --- | --- |
| `key` | `string` |
| `value` | `string` |

### 时间戳

| JSON 表示法 |
| --- |
| ``` { "seconds": string, "nanos": integer } ``` |

| 字段 |  |
| --- | --- |
| `seconds` | `string (int64 format)` 表示世界协调时间 (UTC) 的秒数（从 Unix 纪元 1970-01-01T00:00:00Z 开始算起）。必须介于 -62135596800 到 253402300799 之间（含边界值，对应于 0001-01-01T00:00:00Z 到 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer` 秒数的非负小数部分（以纳秒为单位）。此字段是时长的纳秒部分，而不是秒的替代。对于含小数部分的负秒数，仍必须包含按时间递升的非负纳秒值。必须在 0 到 999,999,999 之间（含边界值）。 |

### 模式

专用基础设施的模式。

| 枚举 |  |
| --- | --- |
| `MODE_UNSPECIFIED` | 默认情况下，系统将使用 `PERFORMANCE_OPTIMIZED`。 |
| `STORAGE_OPTIMIZED` | 这是存储优化型变体。 |
| `PERFORMANCE_OPTIMIZED` | 这是 E2 或同等系列上的性能优化。 |

### FeatureNormType

ScaNN 索引的特征归一化类型。

| 枚举 |  |
| --- | --- |
| `FEATURE_NORM_TYPE_UNSPECIFIED` | 未指定特征归一化类型。 |
| `NONE` | 未应用任何范数。 |
| `UNIT_L2_NORM` | 单位 L2 范数。 |

### DistanceMetric

向量搜索的距离指标。

| 枚举 |  |
| --- | --- |
| `DISTANCE_METRIC_UNSPECIFIED` | 默认值，未指定距离指标。 |
| `DOT_PRODUCT` | 点积距离指标。 |
| `COSINE_DISTANCE` | 余弦距离指标。 |

### 工具注释

[工具注解](https://modelcontextprotocol.io/specification/latest/schema#toolannotations)会发送到 MCP 客户端，用于描述给定工具的基本风险。大多数客户端会将这些提示视为不可信，但可用于决定何时向用户发送确认提示。

除了标题字符串之外，还定义了以下布尔值提示：

- `readOnlyHint`：如果为 true，则该工具不会修改其环境。默认值：false。
- `destructiveHint`：如果为 true，则该工具可以执行破坏性操作。如果为 false，则该工具只能执行添加操作。默认值：true。
- `idempotentHint`：如果为 true，则使用相同参数重复调用该工具不会对其环境产生额外影响。默认值：false。
- `openWorldHint`：如果为 true，则该工具可以与外部实体的“开放世界”进行交互。如果为 false，则该工具只能与内部实体交互。例如，网页搜索工具是开放世界，而记忆工具不是开放世界。

破坏性提示：❌ | 等幂性提示：✅ | 只读提示：✅ | 开放世界提示：❌
