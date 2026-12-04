---
title: "Method: pipelineJobs.cancel"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.pipelineJobs/cancel?hl=zh-cn
---

**Full name**: projects.locations.pipelineJobs.cancel

Cancels a PipelineJob. Starts asynchronous cancellation on the PipelineJob. The server makes a best effort to cancel the pipeline, but success is not guaranteed. Clients can use `PipelineService.GetPipelineJob` or other methods to check whether the cancellation succeeded or whether the pipeline completed despite cancellation. On successful cancellation, the PipelineJob is not deleted; instead it becomes a pipeline with a `PipelineJob.error` value with a `google.rpc.Status.code` of 1, corresponding to `code.CANCELLED`, and `PipelineJob.state` is set to `CANCELLED`.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{name}:cancel`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the PipelineJob to cancel. Format: `projects/{project}/locations/{location}/pipelineJobs/{pipelineJob}`

### Request body

The request body must be empty.

### Response body

If successful, the response body is an empty JSON object.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.pipelineJobs.cancel`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
