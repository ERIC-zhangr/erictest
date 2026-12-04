---
title: "Method: projects.locations.dataStores.list"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.dataStores/list?hl=zh-cn
---

列出给定项目和位置中的 DataStore。

### HTTP 请求

`GET https://vectorsearch.googleapis.com/v1beta/{parent}/dataStores`

### 路径参数

| 参数 |  |
| --- | --- |
| `parent` | `string` 必需。ListDataStoresRequest 的父级值。 |

### 查询参数

| 参数 |  |
| --- | --- |
| `pageSize` | `integer` 可选。请求的页面大小。 服务器返回的项可能要比请求的少。如果未指定，服务器将选择合适的默认值。 |
| `pageToken` | `string` 可选。标识服务器应返回的结果页面的令牌。 |
| `filter` | `string` 可选。过滤结果 |
| `orderBy` | `string` 可选。有关如何对结果进行排序的提示 |

### 请求正文

请求正文必须为空。

### 响应正文

对列出数据存储区的响应消息。

如果成功，响应正文将包含结构如下的数据：

| JSON 表示法 |
| --- |
| ``` DataStore ``` |

| 字段 |  |
| --- | --- |
| `dataStores[]` | `object (DataStore)` DataStore 列表 |
| `nextPageToken` | `string` 标识服务器应返回的结果页面的令牌。 |
| `unreachable[]` | `string` 无序列表。无法到达的位置。 |

### 授权范围

需要以下 OAuth 范围之一：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/vectorsearch`
- `https://www.googleapis.com/auth/vectorsearch.readonly`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。
