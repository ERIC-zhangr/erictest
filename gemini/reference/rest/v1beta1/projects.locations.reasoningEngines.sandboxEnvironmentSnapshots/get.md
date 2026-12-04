---
title: "Method: sandboxEnvironmentSnapshots.get"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentSnapshots/get?hl=zh-cn
---

**Full name**: projects.locations.reasoningEngines.sandboxEnvironmentSnapshots.get

Gets details of the specific `SandboxEnvironmentSnapshot`.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The resource name of the sandbox environment snapshot. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/sandboxEnvironmentSnapshots/{sandboxEnvironmentSnapshot}`

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `SandboxEnvironmentSnapshot`.
