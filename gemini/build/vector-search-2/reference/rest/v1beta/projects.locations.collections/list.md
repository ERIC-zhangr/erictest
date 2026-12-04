---
title: "Method: projects.locations.collections.list"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections/list?hl=zh-cn
---

列出给定项目和位置中的集合。

### HTTP 请求

`GET https://vectorsearch.googleapis.com/v1beta/{parent}/collections`

### 路径参数

| 参数 |  |
| --- | --- |
| `parent` | `string` 必需。ListCollectionsRequest 的父级值 |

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

对列出集合的响应消息

如果成功，响应正文将包含结构如下的数据：

| JSON 表示法 |
| --- |
| ``` Collection ``` |

| 字段 |  |
| --- | --- |
| `collections[]` | `object (Collection)` Collection 的列表 |
| `nextPageToken` | `string` 标识服务器应返回的结果页面的令牌。 |
| `unreachable[]` | `string` 无序列表。无法到达的位置。 |

### 授权范围

需要以下 OAuth 范围：

- `https://www.googleapis.com/auth/cloud-platform`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。

### IAM 权限

需要拥有 `parent` 资源的以下 [IAM](https://cloud.google.com/iam/docs?hl=zh-cn) 权限：

- `vectorsearch.collections.list`

如需了解详情，请参阅 [IAM 文档](https://cloud.google.com/iam/docs?hl=zh-cn)。
