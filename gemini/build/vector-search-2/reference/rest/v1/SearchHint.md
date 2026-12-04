---
title: "SearchHint"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/SearchHint?hl=zh-cn
---

表示对搜索索引引擎的提示。

| JSON 表示法 |
| --- |
| ``` KnnHint ``` |

| 字段 |  |
| --- | --- |
| 要使用的索引类型。以下是互斥字段的列表。在响应中，最多只能设置一个字段： |  |
| `knnHint` | `object (KnnHint)` 可选。如果设置，搜索将使用系统的默认 K-最近邻 (KNN) 索引引擎。 |
| `indexHint` | `object (IndexHint)` 可选。指定搜索应使用特定索引。 |
| 互斥字段的结束位置。 |  |

## KnnHint

此类型没有字段。

如果应明确在系统的默认 K 最近邻 (KNN) 索引引擎上执行搜索，则将使用 KnnHint。

## IndexHint

用于指定要用于搜索的索引的消息。

| JSON 表示法 |
| --- |
| ``` DenseScannParams ``` |

| 字段 |  |
| --- | --- |
| `name` | `string` 必需。用于搜索的索引的资源名称。索引必须位于同一项目、位置和集合中。格式：`projects/{project}/locations/{location}/collections/{collection}/indexes/{index}` |
| 索引的参数。以下是互斥字段的列表。在响应中，最多只能设置一个字段： |  |
| `denseScannParams` | `object (DenseScannParams)` 可选。密集 ScaNN 参数。 |
| 互斥字段的结束位置。 |  |

## DenseScannParams

密集 ScaNN 的参数。

| JSON 表示法 |
| --- |
| ``` { "targetRecall": number } ``` |

| 字段 |  |
| --- | --- |
| `targetRecall` | `number` 可选。搜索的目标召回率。必须是 [0, 1] 范围内的双精度浮点数。虽然搜索旨在实现此召回率，但无法保证一定能实现。 |
