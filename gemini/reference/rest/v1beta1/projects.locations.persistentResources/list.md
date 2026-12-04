---
title: "Method: persistentResources.list"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.persistentResources/list?hl=zh-cn
---

**Full name**: projects.locations.persistentResources.list

Lists PersistentResources in a Location.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{parent}/persistentResources`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Location to list the PersistentResources from. Format: `projects/{project}/locations/{location}`

### Query parameters

`pageSize`

`integer`

Optional. The standard list page size.

`pageToken`

`string`

Optional. The standard list page token. Typically obtained via `ListPersistentResourcesResponse.next_page_token` of the previous [PersistentResourceService.ListPersistentResource][] call.

### Request body

The request body must be empty.

### Response body

Response message for `PersistentResourceService.ListPersistentResources`

If successful, the response body contains data with the following structure:

Fields

`persistentResources[]`

`object (PersistentResource)`

`nextPageToken`

`string`

A token to retrieve next page of results. Pass to `ListPersistentResourcesRequest.page_token` to obtain that page.

| JSON representation |
| --- |
| ``` PersistentResource ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.persistentResources.list`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
