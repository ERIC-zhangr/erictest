---
title: "Method: sandboxEnvironmentTemplates.get"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates/get?hl=zh-cn
---

**Full name**: projects.locations.reasoningEngines.sandboxEnvironmentTemplates.get

Gets details of the specific `SandboxEnvironmentTemplate`.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The resource name of the sandbox environment template. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/sandboxEnvironmentTemplates/{sandboxEnvironmentTemplate}`

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `SandboxEnvironmentTemplate`.
