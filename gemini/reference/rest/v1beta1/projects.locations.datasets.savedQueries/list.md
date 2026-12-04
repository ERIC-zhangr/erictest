---
title: "Method: savedQueries.list"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.savedQueries/list?hl=zh-cn
---

**Full name**: projects.locations.datasets.savedQueries.list

Lists SavedQueries in a Dataset.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{parent}/savedQueries`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Dataset to list SavedQueries from. Format: `projects/{project}/locations/{location}/datasets/{dataset}`

### Query parameters

`filter`

`string`

The standard list filter.

`pageSize`

`integer`

The standard list page size.

`pageToken`

`string`

The standard list page token.

`readMask`

`string (FieldMask format)`

Mask specifying which fields to read.

This is a comma-separated list of fully qualified names of fields. Example: `"user.displayName,photo"`.

`orderBy`

`string`

A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending.

### Request body

The request body must be empty.

### Response body

Response message for `DatasetService.ListSavedQueries`.

If successful, the response body contains data with the following structure:

Fields

`savedQueries[]`

`object (SavedQuery)`

A list of SavedQueries that match the specified filter in the request.

`nextPageToken`

`string`

The standard List next-page token.

| JSON representation |
| --- |
| ``` SavedQuery ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.datasets.get`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
