---
title: "SearchDataObjectsResponse"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/SearchDataObjectsResponse?hl=zh-cn
---

搜索请求的响应。

| JSON 表示法 |
| --- |
| ``` SearchResult ``` |

| 字段 |  |
| --- | --- |
| `results[]` | `object (SearchResult)` 仅限输出。与搜索条件匹配的 dataObject 列表。 |
| `nextPageToken` | `string` 仅限输出。用于检索下一页结果的令牌。传递给 [DataObjectSearchService.SearchDataObjectsRequest.page_token][] 以获取该页面。 |

## SearchResult

单个搜索结果。

| JSON 表示法 |
| --- |
| ``` DataObject ``` |

| 字段 |  |
| --- | --- |
| `dataObject` | `object (DataObject)` 仅限输出。匹配的数据对象。 |
| `distance` | `number` 仅限输出。BatchSearchDataObjects 返回的相似度距离或排名器得分。 |
