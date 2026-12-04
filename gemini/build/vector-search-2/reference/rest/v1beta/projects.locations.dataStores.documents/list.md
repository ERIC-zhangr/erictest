---
title: "Method: projects.locations.dataStores.documents.list"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.dataStores.documents/list?hl=zh-cn
---

列出数据存储区中的文档。

### HTTP 请求

`GET https://vectorsearch.googleapis.com/v1beta/{parent}/documents`

### 路径参数

| 参数 |  |
| --- | --- |
| `parent` | `string` 必需。要列出其中文档的数据存储区的资源名称。格式：`projects/{project}/locations/{location}/dataStores/{dataStore}` |

### 查询参数

| 参数 |  |
| --- | --- |
| `pageSize` | `integer` 可选。请求的页面大小。 服务器返回的项可能要比请求的少。如果未指定，则最多返回 10 个文档。最大值为 1,000；大于 1,000 的值会强制转换为 1,000。 |
| `pageToken` | `string` 可选。标识服务器应返回的结果页面的令牌。 |

### 请求正文

请求正文必须为空。

### 响应正文

`DocumentService.ListDocuments` 的响应消息。

如果成功，响应正文将包含结构如下的数据：

| JSON 表示法 |
| --- |
| ``` Document ``` |

| 字段 |  |
| --- | --- |
| `documents[]` | `object (Document)` 文档列表。 |
| `nextPageToken` | `string` 标识服务器应返回的结果页面的令牌。 |

### 授权范围

需要以下 OAuth 范围之一：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/vectorsearch`
- `https://www.googleapis.com/auth/vectorsearch.readonly`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。
