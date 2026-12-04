---
title: "Method: customJobs.cancel"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.customJobs/cancel?hl=zh-cn
---

**Full name**: projects.locations.customJobs.cancel

Cancels a CustomJob. Starts asynchronous cancellation on the CustomJob. The server makes a best effort to cancel the job, but success is not guaranteed. Clients can use `JobService.GetCustomJob` or other methods to check whether the cancellation succeeded or whether the job completed despite cancellation. On successful cancellation, the CustomJob is not deleted; instead it becomes a job with a `CustomJob.error` value with a `google.rpc.Status.code` of 1, corresponding to `code.CANCELLED`, and `CustomJob.state` is set to `CANCELLED`.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{name}:cancel`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the CustomJob to cancel. Format: `projects/{project}/locations/{location}/customJobs/{customJob}`

### Request body

The request body must be empty.

### Response body

If successful, the response body is an empty JSON object.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.customJobs.cancel`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
