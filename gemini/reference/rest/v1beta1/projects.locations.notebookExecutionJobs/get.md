---
title: "Method: notebookExecutionJobs.get"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookExecutionJobs/get?hl=zh-cn
---

**Full name**: projects.locations.notebookExecutionJobs.get

Gets a NotebookExecutionJob.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the NotebookExecutionJob resource.

### Query parameters

`view`

`enum (NotebookExecutionJobView)`

Optional. The NotebookExecutionJob view. Defaults to BASIC.

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `NotebookExecutionJob`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.notebookExecutionJobs.get`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
