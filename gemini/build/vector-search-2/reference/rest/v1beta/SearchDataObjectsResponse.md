---
title: "SearchDataObjectsResponse"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/SearchDataObjectsResponse?hl=zh-cn
---

搜索请求的响应。

| JSON 表示法 |
| --- |
| ``` SearchResult ``` |

| 字段 |  |
| --- | --- |
| `results[]` | `object (SearchResult)` 仅限输出。与搜索条件匹配的 dataObject 列表。 |
| `nextPageToken` | `string` 仅限输出。用于检索下一页结果的令牌。传递给 [DataObjectSearchService.SearchDataObjectsRequest.page_token][] 以获取该页面。 |
| `searchResponseMetadata` | `object (SearchResponseMetadata)` 仅限输出。有关搜索执行的元数据。 |

## SearchResult

单个搜索结果。

| JSON 表示法 |
| --- |
| ``` DataObject ``` |

| 字段 |  |
| --- | --- |
| `dataObject` | `object (DataObject)` 仅限输出。匹配的数据对象。 |
| `distance` | `number` 仅限输出。BatchSearchDataObjects 返回的相似度距离或排名器得分。 |

## SearchResponseMetadata

有关搜索执行的元数据。

| JSON 表示法 |
| --- |
| ``` Status ``` |

| 字段 |  |
| --- | --- |
| `warnings[]` | `object (Status)` 仅限输出。执行期间出现的警告或非严重错误。 |
| 联合字段 `index_type`。所用索引的类型。`index_type` 只能是下列其中一项： |  |
| `usedIndex` | `object (IndexInfo)` 表示搜索使用了特定索引。 |
| `usedKnn` | `boolean` 仅限输出。如果为 true，则表示搜索使用了系统的默认 K 最近邻 (KNN) 索引引擎。 |

## IndexInfo

指明搜索所用索引的消息。

| JSON 表示法 |
| --- |
| ``` { "name": string } ``` |

| 字段 |  |
| --- | --- |
| `name` | `string` 仅限输出。搜索所用索引的资源名称。格式：`projects/{project}/locations/{location}/collections/{collection}/indexes/{index}` |
