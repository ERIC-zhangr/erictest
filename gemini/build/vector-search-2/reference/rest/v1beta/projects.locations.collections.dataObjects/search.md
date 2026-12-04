---
title: "Method: projects.locations.collections.dataObjects.search"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/search?hl=zh-cn
---

搜索数据对象。

### HTTP 请求

`POST https://vectorsearch.googleapis.com/v1beta/{parent}/dataObjects:search`

### 路径参数

| 参数 |  |
| --- | --- |
| `parent` | `string` 必需。要搜索的集合的资源名称。格式：`projects/{project}/locations/{location}/collections/{collection}` |

### 请求正文

请求正文中包含结构如下的数据：

| JSON 表示法 |
| --- |
| ``` search_type ``` |

| 字段 |  |
| --- | --- |
| `pageSize` | `integer` 可选。标准列表页面大小。仅支持 KNN。如果未设置，则最多返回 search_type.top_k 个结果。最大值为 1,000；大于 1,000 的值将被强制转换为 1,000。 |
| `pageToken` | `string` 可选。标准列表页面令牌。 通常通过上一个 `DataObjectSearchService.SearchDataObjects` 调用的 `SearchDataObjectsResponse.next_page_token` 获取。 |
| 联合字段 `search_type`。要搜索的查询。`search_type` 只能是下列其中一项： |  |
| `vectorSearch` | `object (VectorSearch)` 一种向量搜索操作。 |
| `semanticSearch` | `object (SemanticSearch)` 语义搜索操作。 |
| `textSearch` | `object (TextSearch)` 可选。文本搜索操作。 |

### 响应正文

如果成功，则响应正文包含一个 `SearchDataObjectsResponse` 实例。

### 授权范围

需要以下 OAuth 范围：

- `https://www.googleapis.com/auth/cloud-platform`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。

### IAM 权限

需要拥有 `parent` 资源的以下 [IAM](https://cloud.google.com/iam/docs?hl=zh-cn) 权限：

- `vectorsearch.dataObjects.search`

如需了解详情，请参阅 [IAM 文档](https://cloud.google.com/iam/docs?hl=zh-cn)。
