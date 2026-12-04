---
title: "Method: models.serverStreamingPredict"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/serverStreamingPredict?hl=zh-cn
---

**Full name**: projects.locations.publishers.models.serverStreamingPredict

Perform a server-side streaming online prediction request for Vertex LLM streaming.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{endpoint}:serverStreamingPredict`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`endpoint`

`string`

Required. The name of the Endpoint requested to serve the prediction. Format: `projects/{project}/locations/{location}/endpoints/{endpoint}`

### Request body

The request body contains data with the following structure:

Fields

`inputs[]`

`object (Tensor)`

The prediction input.

`parameters`

`object (Tensor)`

The parameters that govern the prediction.

### Response body

If successful, the response body contains a stream of `StreamingPredictResponse` instances.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `endpoint` resource:

- `aiplatform.endpoints.predict`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
