---
title: "Method: memories.list"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.memories/list?hl=zh-cn
---

**Full name**: projects.locations.reasoningEngines.memories.list

List Memories.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{parent}/memories`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the ReasoningEngine to list the Memories under. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### Query parameters

`filter`

`string`

Optional. The standard list filter. More detail in [AIP-160](https://google.aip.dev/160).

Supported fields: * `scope` (as a JSON string with equality match only) * `topics` (i.e. `topics.custom_memory_topic_label: "example topic" OR topics.managed_memory_topic: USER_PREFERENCES`)

`pageSize`

`integer`

Optional. The standard list page size.

`pageToken`

`string`

Optional. The standard list page token.

`orderBy`

`string`

Optional. The standard list order by string. If not specified, the default order is `createTime desc`. If specified, the default sorting order of provided fields is ascending.

More detail in [AIP-132](https://google.aip.dev/132).

Supported fields: * `createTime` * `updateTime`

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `ListMemoriesResponse`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.memories.list`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
