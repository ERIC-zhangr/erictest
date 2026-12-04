---
title: "Method: datasetVersions.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.datasetVersions/create?hl=zh-cn
---

**Full name**: projects.locations.datasets.datasetVersions.create

Create a version from a Dataset.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/datasetVersions`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The name of the Dataset resource. Format: `projects/{project}/locations/{location}/datasets/{dataset}`

### Request body

The request body contains an instance of `DatasetVersion`.

### Response body

If successful, the response body contains a newly created instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.datasetVersions.create`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
