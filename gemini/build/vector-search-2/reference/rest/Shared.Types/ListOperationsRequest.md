---
title: "ListOperationsRequest"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsRequest?hl=zh-cn
---

`Operations.ListOperations` 的请求消息。

| JSON 表示法 |
| --- |
| ``` { "name": string, "filter": string, "pageSize": integer, "pageToken": string, "returnPartialSuccess": boolean } ``` |

| 字段 |  |
| --- | --- |
| `name` | `string` 操作的父级资源名称。 |
| `filter` | `string` 标准列表过滤条件。 |
| `pageSize` | `integer` 标准列表页面大小。 |
| `pageToken` | `string` 标准列表页面令牌。 |
| `returnPartialSuccess` | `boolean` 如果设置为 `true`，则可访问的操作会正常返回，而不可访问的操作会在 `ListOperationsResponse.unreachable` 字段中返回。 仅在跨集合读取时才能设置为 `true`。例如，当 `parent` 设置为 `"projects/example/locations/-"` 时。 默认情况下不支持此字段，如果设置此字段，除非在服务或产品特定文档中另有明确说明，否则将导致 `UNIMPLEMENTED` 错误。 |
