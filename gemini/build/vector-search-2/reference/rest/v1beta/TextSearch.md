---
title: "TextSearch"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/TextSearch?hl=zh-cn
---

定义文本搜索操作。

| JSON 表示法 |
| --- |
| ``` OutputFields ``` |

| 字段 |  |
| --- | --- |
| `searchText` | `string` 必需。查询文本。 |
| `dataFieldNames[]` | `string` 必需。要搜索的数据字段名称。 |
| `outputFields` | `object (OutputFields)` 可选。要在搜索结果中返回的字段。 |
| `filter` | `object (Struct format)` 可选。JSON 过滤表达式，例如 `{"genre": {"$eq": "sci-fi"}}`，以 `google.protobuf.Struct` 表示。 |
| `topK` | `integer` 可选。要返回的结果的数量。 |
