---
title: "ListLocationsResponse"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListLocationsResponse?hl=zh-cn
---

`Locations.ListLocations` 的响应消息。

| JSON 表示法 |
| --- |
| ``` Location ``` |

| 字段 |  |
| --- | --- |
| `locations[]` | `object (Location)` 与请求中指定的过滤条件匹配的位置列表。 |
| `nextPageToken` | `string` 标准列表下一页令牌。 |

## 位置

该资源表示 Google Cloud 位置。

| JSON 表示法 |
| --- |
| ``` { "name": string, "locationId": string, "displayName": string, "labels": { string: string, ... }, "metadata": { "@type": string, field1: ..., ... } } ``` |

| 字段 |  |
| --- | --- |
| `name` | `string` 位置对应的资源名称，可能因实现方式而异。例如 `"projects/example-project/locations/us-east1"` |
| `locationId` | `string` 此位置的规范 ID。例如：`"us-east1"`。 |
| `displayName` | `string` 此位置的易记名称，通常是附近城市的名称。例如，“Tokyo”。 |
| `labels` | `map (key: string, value: string)` 此位置的跨服务属性。例如 ``` {"cloud.googleapis.com/region": "us-east1"} ``` 包含一系列 `"key": value` 对的对象。示例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `metadata` | `object` 服务专属元数据。例如，指定位置的可用容量。 包含任意类型的字段的对象。附加字段 `"@type"` 包含用于标示相应类型的 URI。示例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |
