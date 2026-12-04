---
title: "Method: hyperparameterTuningJobs.cancel"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.hyperparameterTuningJobs/cancel?hl=zh-cn
---

**Full name**: projects.locations.hyperparameterTuningJobs.cancel

Cancels a HyperparameterTuningJob. Starts asynchronous cancellation on the HyperparameterTuningJob. The server makes a best effort to cancel the job, but success is not guaranteed. Clients can use `JobService.GetHyperparameterTuningJob` or other methods to check whether the cancellation succeeded or whether the job completed despite cancellation. On successful cancellation, the HyperparameterTuningJob is not deleted; instead it becomes a job with a `HyperparameterTuningJob.error` value with a `google.rpc.Status.code` of 1, corresponding to `code.CANCELLED`, and `HyperparameterTuningJob.state` is set to `CANCELLED`.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{name}:cancel`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the HyperparameterTuningJob to cancel. Format: `projects/{project}/locations/{location}/hyperparameterTuningJobs/{hyperparameterTuningJob}`

### Request body

The request body must be empty.

### Response body

If successful, the response body is an empty JSON object.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.hyperparameterTuningJobs.cancel`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
