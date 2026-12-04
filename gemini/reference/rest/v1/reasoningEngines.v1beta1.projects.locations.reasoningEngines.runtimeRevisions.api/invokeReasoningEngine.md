---
title: "Method: api.invokeReasoningEngine"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/reasoningEngines.v1beta1.projects.locations.reasoningEngines.runtimeRevisions.api/invokeReasoningEngine?hl=zh-cn
---

**Full name**: reasoningEngines.v1beta1.projects.locations.reasoningEngines.runtimeRevisions.api.invokeReasoningEngine

Invokes reasoning engine with arbitrary HTTP requests for both unary and server-side streaming cases.

### Endpoint

                patch

`https://{service-endpoint}/reasoningEngines/v1beta1/{name}/api/**`

`PATCH https://{service-endpoint}/reasoningEngines/v1beta1/{name}/api/**`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the ReasoningEngine resource to use. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}` or `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/runtimeRevisions/{runtimeRevision}`

### Request body

The request body contains an instance of `HttpBody`.

### Response body

If successful, the response is a generic HTTP response whose format is defined by the method.

### IAM Permissions

Requires **one of** the following [IAM](https://cloud.google.com/iam/docs) permissions on the `name` resource, depending on the resource type:

- `aiplatform.reasoningEngines.query`
- `aiplatform.reasoningEngineRuntimeRevisions.query`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
