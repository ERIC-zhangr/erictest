---
title: "Method: batchPredictionJobs.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs/create?hl=zh-cn
---

**Full name**: projects.locations.batchPredictionJobs.create

Creates a BatchPredictionJob. A BatchPredictionJob once created will right away be attempted to start.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/batchPredictionJobs`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Location to create the BatchPredictionJob in. Format: `projects/{project}/locations/{location}`

### Request body

The request body contains an instance of `BatchPredictionJob`.

### Response body

If successful, the response body contains a newly created instance of `BatchPredictionJob`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.batchPredictionJobs.create`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
