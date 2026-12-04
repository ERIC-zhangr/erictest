---
title: "Method: memories.delete"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.memories/delete?hl=zh-cn
---

**Full name**: projects.locations.reasoningEngines.memories.delete

Delete a Memory.

### Endpoint

                delete

`https://{service-endpoint}/v1beta1/{name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The resource name of the Memory to delete. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/memories/{memory}`

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `Operation`.
