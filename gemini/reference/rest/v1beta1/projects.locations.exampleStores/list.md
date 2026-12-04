---
title: "Method: exampleStores.list"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/list?hl=zh-cn
---

**Full name**: projects.locations.exampleStores.list

List ExampleStores in a Location.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{parent}/exampleStores`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Location to list the ExampleStores from. Format: `projects/{project}/locations/{location}`

### Query parameters

`filter`

`string`

Optional. The standard list filter. More detail in [AIP-160](https://google.aip.dev/160).

`pageSize`

`integer`

Optional. The standard list page size.

`pageToken`

`string`

Optional. The standard list page token.

### Request body

The request body must be empty.

### Response body

Response message for `ExampleStoreService.ListExampleStores`.

If successful, the response body contains data with the following structure:

Fields

`exampleStores[]`

`object (ExampleStore)`

List of ExampleStore in the requested page.

`nextPageToken`

`string`

A token to retrieve the next page of results. Pass to `ListExampleStoresRequest.page_token` to obtain that page.

| JSON representation |
| --- |
| ``` ExampleStore ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.exampleStores.list`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
