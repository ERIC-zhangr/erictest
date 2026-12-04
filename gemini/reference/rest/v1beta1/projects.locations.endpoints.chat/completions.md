---
title: "Method: chat.completions"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints.chat/completions?hl=zh-cn
---

**Full name**: projects.locations.endpoints.chat.completions

Exposes an OpenAI-compatible endpoint for chat completions.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{endpoint}/chat/completions`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`endpoint`

`string`

Required. The name of the endpoint requested to serve the prediction. Format: `projects/{project}/locations/{location}/endpoints/{endpoint}`

### Request body

The request body contains an instance of `HttpBody`.

### Response body

If successful, the response is a generic HTTP response whose format is defined by the method.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `endpoint` resource:

- `aiplatform.endpoints.predict`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
