---
title: "Method: sessions.appendEvent"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions/appendEvent?hl=zh-cn
---

**Full name**: projects.locations.reasoningEngines.sessions.appendEvent

Appends an event to a given session.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{name}:appendEvent`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The resource name of the session to append event to. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/sessions/{session}`

### Request body

The request body contains an instance of `SessionEvent`.

### Response body

If successful, the response body is empty.
