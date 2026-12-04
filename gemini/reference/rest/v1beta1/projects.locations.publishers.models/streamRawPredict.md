---
title: "Method: models.streamRawPredict"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/streamRawPredict?hl=zh-cn
---

**Full name**: projects.locations.publishers.models.streamRawPredict

Perform a streaming online prediction with an arbitrary HTTP payload.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{endpoint}:streamRawPredict`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`endpoint`

`string`

Required. The name of the Endpoint requested to serve the prediction. Format: `projects/{project}/locations/{location}/endpoints/{endpoint}` or `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}`

### Request body

The request body contains data with the following structure:

Fields

`httpBody`

`object (HttpBody)`

The prediction input. Supports HTTP headers and arbitrary data payload.

### Response body

If successful, the response is a generic HTTP response whose format is defined by the method.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `endpoint` resource:

- `aiplatform.endpoints.predict`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
