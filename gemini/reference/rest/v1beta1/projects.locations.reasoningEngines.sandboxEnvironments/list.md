---
title: "Method: sandboxEnvironments.list"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments/list?hl=zh-cn
---

**Full name**: projects.locations.reasoningEngines.sandboxEnvironments.list

Lists `SandboxEnvironment`s in a given reasoning engine.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{parent}/sandboxEnvironments`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the reasoning engine to list sandbox environments from. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### Query parameters

`filter`

`string`

Optional. The standard list filter. More detail in [AIP-160](https://google.aip.dev/160).

`pageSize`

`integer`

Optional. The maximum number of SandboxEnvironments to return. The service may return fewer than this value. If unspecified, at most 100 SandboxEnvironments will be returned.

`pageToken`

`string`

Optional. The standard list page token, received from a previous `sandboxEnvironments.list` call. Provide this to retrieve the subsequent page.

### Request body

The request body must be empty.

### Response body

Response message for `SandboxEnvironmentService.ListSandboxEnvironments`.

If successful, the response body contains data with the following structure:

Fields

`sandboxEnvironments[]`

`object (SandboxEnvironment)`

The SandboxEnvironments matching the request.

`nextPageToken`

`string`

A token, which can be sent as `ListSandboxEnvironmentsRequest.page_token` to retrieve the next page. Absence of this field indicates there are no subsequent pages.

| JSON representation |
| --- |
| ``` SandboxEnvironment ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.sandboxEnvironments.list`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
