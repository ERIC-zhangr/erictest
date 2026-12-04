---
title: "Method: endpoints.list"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/list?hl=zh-cn
---

**Full name**: projects.locations.endpoints.list

Lists endpoints in a Location.

### Endpoint

                get

`https://{service-endpoint}/v1/{parent}/endpoints`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Location from which to list the endpoints. Format: `projects/{project}/locations/{location}`

### Query parameters

`filter`

`string`

Optional. An expression for filtering the results of the request. For field names both snake_case and camelCase are supported.

- `endpoint` supports `=` and `!=`. `endpoint` represents the Endpoint id, i.e. the last segment of the Endpoint's `resource name`.
- `displayName` supports `=` and `!=`.
- `labels` supports general map functions that is:

  - `labels.key=value` - key:value equality
  - `labels.key:*` or `labels:key` - key existence
  - A key including a space must be quoted. `labels."a key"`.

- `base_model_name` only supports `=`.

Some examples:

- `endpoint=1`
- `displayName="myDisplayName"`
- `labels.myKey="myValue"`
- `baseModelName="text-bison"`

`pageSize`

`integer`

Optional. The standard list page size.

`pageToken`

`string`

Optional. The standard list page token. Typically obtained via `ListEndpointsResponse.next_page_token` of the previous `EndpointService.ListEndpoints` call.

`readMask`

`string (FieldMask format)`

Optional. Mask specifying which fields to read.

This is a comma-separated list of fully qualified names of fields. Example: `"user.displayName,photo"`.

`orderBy`

`string`

A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. Supported fields:

- `displayName`
- `createTime`
- `updateTime`

Example: `displayName, createTime desc`.

`gdcZone`

`string`

Optional. Configures the Google Distributed Cloud (GDC) environment for online prediction. Only set this field when the Endpoint is to be deployed in a GDC environment.

### Request body

The request body must be empty.

### Response body

Response message for `EndpointService.ListEndpoints`.

If successful, the response body contains data with the following structure:

Fields

`endpoints[]`

`object (Endpoint)`

List of endpoints in the requested page.

`nextPageToken`

`string`

A token to retrieve the next page of results. Pass to `ListEndpointsRequest.page_token` to obtain that page.

| JSON representation |
| --- |
| ``` Endpoint ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.endpoints.list`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
