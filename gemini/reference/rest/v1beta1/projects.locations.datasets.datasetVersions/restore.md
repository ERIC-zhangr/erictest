---
title: "Method: datasetVersions.restore"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.datasetVersions/restore?hl=zh-cn
---

**Full name**: projects.locations.datasets.datasetVersions.restore

Restores a dataset version.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{name}:restore`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the DatasetVersion resource. Format: `projects/{project}/locations/{location}/datasets/{dataset}/datasetVersions/{datasetVersion}`

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.datasetVersions.restore`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
