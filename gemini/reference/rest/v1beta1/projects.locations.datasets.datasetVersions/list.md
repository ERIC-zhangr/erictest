---
title: "Method: datasetVersions.list"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.datasetVersions/list?hl=zh-cn
---

**Full name**: projects.locations.datasets.datasetVersions.list

Lists DatasetVersions in a Dataset.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{parent}/datasetVersions`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Dataset to list DatasetVersions from. Format: `projects/{project}/locations/{location}/datasets/{dataset}`

### Query parameters

`filter`

`string`

Optional. The standard list filter.

`pageSize`

`integer`

Optional. The standard list page size.

`pageToken`

`string`

Optional. The standard list page token.

`readMask`

`string (FieldMask format)`

Optional. Mask specifying which fields to read.

This is a comma-separated list of fully qualified names of fields. Example: `"user.displayName,photo"`.

`orderBy`

`string`

Optional. A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending.

### Request body

The request body must be empty.

### Response body

Response message for `DatasetService.ListDatasetVersions`.

If successful, the response body contains data with the following structure:

Fields

`datasetVersions[]`

`object (DatasetVersion)`

A list of DatasetVersions that matches the specified filter in the request.

`nextPageToken`

`string`

The standard List next-page token.

| JSON representation |
| --- |
| ``` DatasetVersion ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.datasetVersions.list`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
