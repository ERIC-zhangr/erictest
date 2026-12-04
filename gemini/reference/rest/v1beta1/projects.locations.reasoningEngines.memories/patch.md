---
title: "Method: memories.patch"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.memories/patch?hl=zh-cn
---

**Full name**: projects.locations.reasoningEngines.memories.patch

Update a Memory.

### Endpoint

                patch

`https://{service-endpoint}/v1beta1/{memory.name}`

`PATCH https://{service-endpoint}/v1beta1/{memory.name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`memory.name`

`string`

Identifier. Represents the resource name of the Memory. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/memories/{memory}`

### Query parameters

`updateMask`

`string (FieldMask format)`

Optional. Mask specifying which fields to update. The following fields are immutable:

- `scope`
- `memoryType`

This is a comma-separated list of fully qualified names of fields. Example: `"user.displayName,photo"`.

### Request body

The request body contains an instance of `Memory`.

### Response body

If successful, the response body contains an instance of `Operation`.
