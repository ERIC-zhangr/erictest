---
title: "Method: sessions.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions/create?hl=zh-cn
---

**Full name**: projects.locations.reasoningEngines.sessions.create

Creates a new `Session`.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/sessions`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the location to create the session in. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### Query parameters

`sessionId`

`string`

Optional. The user defined id to use for session, which will become the final component of the session resource name. If not provided, Agent Platform will generate a value for this id.

This value may be up to 63 characters, and valid characters are `[a-z0-9-]`. The first and last characters must be a letter or number.

Prefer an id that contains at least one letter. An id made up only of digits cannot be reused by a new session until the original session has been permanently deleted, which happens some time after you delete it. An id containing a letter becomes available again as soon as the session is deleted.

### Request body

The request body contains an instance of `Session`.

### Response body

If successful, the response body contains a newly created instance of `Operation`.
