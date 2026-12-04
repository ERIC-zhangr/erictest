---
title: "Method: batchPredictionJobs.delete"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs/delete?hl=zh-cn
---

**Full name**: projects.locations.batchPredictionJobs.delete

Deletes a BatchPredictionJob. Can only be called on jobs that already finished.

### Endpoint

                delete

`https://{service-endpoint}/v1beta1/{name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the BatchPredictionJob resource to be deleted. Format: `projects/{project}/locations/{location}/batchPredictionJobs/{batchPredictionJob}`

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.batchPredictionJobs.delete`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
