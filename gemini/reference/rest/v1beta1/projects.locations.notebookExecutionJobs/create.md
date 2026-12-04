---
title: "Method: notebookExecutionJobs.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookExecutionJobs/create?hl=zh-cn
---

**Full name**: projects.locations.notebookExecutionJobs.create

Creates a NotebookExecutionJob.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/notebookExecutionJobs`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Location to create the NotebookExecutionJob. Format: `projects/{project}/locations/{location}`

### Query parameters

`notebookExecutionJobId`

`string`

Optional. user specified id for the NotebookExecutionJob.

### Request body

The request body contains an instance of `NotebookExecutionJob`.

### Response body

If successful, the response body contains a newly created instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.notebookExecutionJobs.create`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
