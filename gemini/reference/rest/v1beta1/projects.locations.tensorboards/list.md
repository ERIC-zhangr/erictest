---
title: "Method: tensorboards.list"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/list?hl=zh-cn
---

**Full name**: projects.locations.tensorboards.list

Lists Tensorboards in a Location.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{parent}/tensorboards`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Location to list Tensorboards. Format: `projects/{project}/locations/{location}`

### Query parameters

`filter`

`string`

Lists the Tensorboards that match the filter expression.

`pageSize`

`integer`

The maximum number of Tensorboards to return. The service may return fewer than this value. If unspecified, at most 100 Tensorboards are returned. The maximum value is 100; values above 100 are coerced to 100.

`pageToken`

`string`

A page token, received from a previous `TensorboardService.ListTensorboards` call. Provide this to retrieve the subsequent page.

When paginating, all other parameters provided to `TensorboardService.ListTensorboards` must match the call that provided the page token.

`orderBy`

`string`

Field to use to sort the list.

`readMask`

`string (FieldMask format)`

Mask specifying which fields to read.

This is a comma-separated list of fully qualified names of fields. Example: `"user.displayName,photo"`.

### Request body

The request body must be empty.

### Response body

Response message for `TensorboardService.ListTensorboards`.

If successful, the response body contains data with the following structure:

Fields

`tensorboards[]`

`object (Tensorboard)`

The Tensorboards mathching the request.

`nextPageToken`

`string`

A token, which can be sent as `ListTensorboardsRequest.page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages.

| JSON representation |
| --- |
| ``` Tensorboard ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.tensorboards.list`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
