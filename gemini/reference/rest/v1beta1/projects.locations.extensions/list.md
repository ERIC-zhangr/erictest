---
title: "Method: extensions.list"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions/list?hl=zh-cn
---

**Full name**: projects.locations.extensions.list

Lists extensions in a location.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{parent}/extensions`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Location to list the extensions from. Format: `projects/{project}/locations/{location}`

### Query parameters

`filter`

`string`

Optional. The standard list filter. Supported fields: * `displayName` * `createTime` * `updateTime`

More detail in [AIP-160](https://google.aip.dev/160).

`pageSize`

`integer`

Optional. The standard list page size.

`pageToken`

`string`

Optional. The standard list page token.

`orderBy`

`string`

Optional. A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. Supported fields: * `displayName` * `createTime` * `updateTime`

Example: `displayName, createTime desc`.

### Request body

The request body must be empty.

### Response body

Response message for `ExtensionRegistryService.ListExtensions`

If successful, the response body contains data with the following structure:

Fields

`extensions[]`

`object (Extension)`

List of Extension in the requested page.

`nextPageToken`

`string`

A token to retrieve the next page of results. Pass to `ListExtensionsRequest.page_token` to obtain that page.

| JSON representation |
| --- |
| ``` Extension ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.extensions.list`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
