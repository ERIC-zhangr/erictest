---
title: "Method: evaluations.get"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations/get?hl=zh-cn
---

**Full name**: projects.locations.models.evaluations.get

Gets a ModelEvaluation.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the ModelEvaluation resource. Format: `projects/{project}/locations/{location}/models/{model}/evaluations/{evaluation}`

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `ModelEvaluation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.modelEvaluations.get`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
