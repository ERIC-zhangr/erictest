---
title: "Method: sandboxEnvironments.get"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments/get?hl=zh-cn
---

**Full name**: projects.locations.reasoningEngines.sandboxEnvironments.get

Gets details of the specific `SandboxEnvironment`.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The resource name of the sandbox environment. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/sandboxEnvironments/{sandboxEnvironment}`

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `SandboxEnvironment`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.sandboxEnvironments.get`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
