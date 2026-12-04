---
title: "Method: sessions.list"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions/list?hl=zh-cn
---

**Full name**: projects.locations.reasoningEngines.sessions.list

Lists `Sessions` in a given reasoning engine.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{parent}/sessions`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the location to list sessions from. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### Query parameters

`pageSize`

`integer`

Optional. The maximum number of sessions to return. The service may return fewer than this value. If unspecified, the default page size is 100. Values greater than 100 will be capped at 100.

`pageToken`

`string`

Optional. The `nextPageToken` value returned from a previous list `SessionService.ListSessions` call.

`filter`

`string`

Optional. The standard list filter. Supported fields: * `displayName` * `userId` * `labels`

Example: `displayName="abc"`, `userId="123"`, `labels.key="value"`.

`orderBy`

`string`

Optional. A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. Supported fields: * `createTime` * `updateTime`

Example: `createTime desc`.

### Request body

The request body must be empty.

### Response body

Response message for `SessionService.ListSessions`.

If successful, the response body contains data with the following structure:

Fields

`sessions[]`

`object (Session)`

A list of sessions matching the request.

`nextPageToken`

`string`

A token, which can be sent as `ListSessionsRequest.page_token` to retrieve the next page. Absence of this field indicates there are no subsequent pages.

| JSON representation |
| --- |
| ``` Session ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.sessions.list`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
