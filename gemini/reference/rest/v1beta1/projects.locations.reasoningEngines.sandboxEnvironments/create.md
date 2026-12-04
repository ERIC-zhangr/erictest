---
title: "Method: sandboxEnvironments.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments/create?hl=zh-cn
---

**Full name**: projects.locations.reasoningEngines.sandboxEnvironments.create

Creates a `SandboxEnvironment` in a given reasoning engine.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/sandboxEnvironments`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the reasoning engine to create the SandboxEnvironment in. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`.

### Request body

The request body contains an instance of `SandboxEnvironment`.

### Response body

If successful, the response body contains a newly created instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.sandboxEnvironments.create`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
