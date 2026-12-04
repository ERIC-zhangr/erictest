---
title: "Method: sandboxEnvironmentTemplates.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates/create?hl=zh-cn
---

**Full name**: projects.locations.reasoningEngines.sandboxEnvironmentTemplates.create

Creates a `SandboxEnvironmentTemplate` in a given reasoning engine.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/sandboxEnvironmentTemplates`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the reasoning engine to create the SandboxEnvironmentTemplate in. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`.

### Request body

The request body contains an instance of `SandboxEnvironmentTemplate`.

### Response body

If successful, the response body contains a newly created instance of `Operation`.
