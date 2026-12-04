---
title: "Method: pipelineJobs.list"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs/list?hl=zh-cn
---

**Full name**: projects.locations.pipelineJobs.list

Lists PipelineJobs in a Location.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{parent}/pipelineJobs`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Location to list the PipelineJobs from. Format: `projects/{project}/locations/{location}`

### Query parameters

`filter`

`string`

Lists the PipelineJobs that match the filter expression. The following fields are supported:

- `pipelineName`: Supports `=` and `!=` comparisons.
- `displayName`: Supports `=`, `!=` comparisons, and `:` wildcard.
- `pipelineJobUserId`: Supports `=`, `!=` comparisons, and `:` wildcard.  for example, can check if pipeline's displayName contains *step* by  doing displayName:\"*step*\"
- `state`: Supports `=` and `!=` comparisons.
- `createTime`: Supports `=`, `!=`, `<`, `>`, `<=`, and `>=` comparisons.  Values must be in RFC 3339 format.
- `updateTime`: Supports `=`, `!=`, `<`, `>`, `<=`, and `>=` comparisons.  Values must be in RFC 3339 format.
- `endTime`: Supports `=`, `!=`, `<`, `>`, `<=`, and `>=` comparisons.  Values must be in RFC 3339 format.
- `labels`: Supports key-value equality and key presence.
- `templateUri`: Supports `=`, `!=` comparisons, and `:` wildcard.
- `templateMetadata.version`: Supports `=`, `!=` comparisons, and `:`  wildcard.

Filter expressions can be combined together using logical operators (`AND` & `OR`). For example: `pipelineName="test" AND createTime>"2020-05-18T13:30:00Z"`.

The syntax to define filter expression is based on [https://google.aip.dev/160](https://google.aip.dev/160).

Examples:

- `createTime>"2021-05-18T00:00:00Z" OR                     updateTime>"2020-05-18T00:00:00Z"` PipelineJobs created or updated  after 2020-05-18 00:00:00 UTC.
- `labels.env = "prod"`  PipelineJobs with label "env" set to "prod".

`pageSize`

`integer`

The standard list page size.

`pageToken`

`string`

The standard list page token. Typically obtained via `ListPipelineJobsResponse.next_page_token` of the previous `PipelineService.ListPipelineJobs` call.

`orderBy`

`string`

A comma-separated list of fields to order by. The default sort order is in ascending order. Use "desc" after a field name for descending. You can have multiple orderBy fields provided e.g. "createTime desc, endTime", "endTime, startTime, updateTime" For example, using "createTime desc, endTime" will order results by create time in descending order, and if there are multiple jobs having the same create time, order them by the end time in ascending order. if orderBy is not specified, it will order by default order is create time in descending order. Supported fields:

- `createTime`
- `updateTime`
- `endTime`
- `startTime`

`readMask`

`string (FieldMask format)`

Mask specifying which fields to read.

This is a comma-separated list of fully qualified names of fields. Example: `"user.displayName,photo"`.

### Request body

The request body must be empty.

### Response body

Response message for `PipelineService.ListPipelineJobs`

If successful, the response body contains data with the following structure:

Fields

`pipelineJobs[]`

`object (PipelineJob)`

List of PipelineJobs in the requested page.

`nextPageToken`

`string`

A token to retrieve the next page of results. Pass to `ListPipelineJobsRequest.page_token` to obtain that page.

| JSON representation |
| --- |
| ``` PipelineJob ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.pipelineJobs.list`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
