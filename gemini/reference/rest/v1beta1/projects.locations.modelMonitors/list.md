---
title: "Method: modelMonitors.list"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/list?hl=zh-cn
---

**Full name**: projects.locations.modelMonitors.list

Lists ModelMonitors in a Location.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{parent}/modelMonitors`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Location to list the ModelMonitors from. Format: `projects/{project}/locations/{location}`

### Query parameters

`filter`

`string`

The standard list filter. More detail in [AIP-160](https://google.aip.dev/160).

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

### Request body

The request body must be empty.

### Response body

Response message for `ModelMonitoringService.ListModelMonitors`

If successful, the response body contains data with the following structure:

Fields

`modelMonitors[]`

`object (ModelMonitor)`

List of ModelMonitor in the requested page.

`nextPageToken`

`string`

A token to retrieve the next page of results. Pass to `ListModelMonitorsRequest.page_token` to obtain that page.

| JSON representation |
| --- |
| ``` ModelMonitor ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.modelMonitors.list`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
