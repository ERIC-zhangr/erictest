---
title: "Method: reasoningEngines.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/create?hl=zh-cn
---

**Full name**: projects.locations.reasoningEngines.create

Creates a reasoning engine.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/reasoningEngines`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Location to create the ReasoningEngine in. Format: `projects/{project}/locations/{location}`

### Request body

The request body contains an instance of `ReasoningEngine`.

### Response body

If successful, the response body contains a newly created instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.reasoningEngines.create`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
