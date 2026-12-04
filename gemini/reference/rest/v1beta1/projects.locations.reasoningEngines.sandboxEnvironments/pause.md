---
title: "Method: sandboxEnvironments.pause"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments/pause?hl=zh-cn
---

**Full name**: projects.locations.reasoningEngines.sandboxEnvironments.pause

Pauses the specific `SandboxEnvironment`.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{name}:pause`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The resource name of the sandbox environment to pause. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/sandboxEnvironments/{sandboxEnvironment}`

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `Operation`.
