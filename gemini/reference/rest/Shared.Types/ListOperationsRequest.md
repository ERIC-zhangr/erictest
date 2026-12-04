---
title: "ListOperationsRequest"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsRequest?hl=zh-cn
---

The request message for `Operations.ListOperations`.

Fields

`name`

`string`

The name of the operation's parent resource.

`filter`

`string`

The standard list filter.

`pageSize`

`integer`

The standard list page size.

`pageToken`

`string`

The standard list page token.

`returnPartialSuccess`

`boolean`

When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the `ListOperationsResponse.unreachable` field.

This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`.

This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation.

| JSON representation |
| --- |
| ``` { "name": string, "filter": string, "pageSize": integer, "pageToken": string, "returnPartialSuccess": boolean } ``` |
