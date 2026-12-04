---
title: "OutputFields"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/OutputFields?hl=zh-cn
---

为 DataObject 中的数据定义输出字段结构体。

| JSON 表示法 |
| --- |
| ``` { "dataFields": [ string ], "vectorFields": [ string ], "metadataFields": [ string ] } ``` |

| 字段 |  |
| --- | --- |
| `dataFields[]` | `string` 可选。要包含在输出中的数据字段中的字段。 |
| `vectorFields[]` | `string` 可选。要包含在输出中的向量字段中的字段。 |
| `metadataFields[]` | `string` 可选。要包含在输出中的 DataObject 元数据中的字段。 |
