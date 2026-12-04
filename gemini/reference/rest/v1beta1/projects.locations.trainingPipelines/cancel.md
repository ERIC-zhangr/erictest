---
title: "Method: trainingPipelines.cancel"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines/cancel?hl=zh-cn
---

**Full name**: projects.locations.trainingPipelines.cancel

Cancels a TrainingPipeline. Starts asynchronous cancellation on the TrainingPipeline. The server makes a best effort to cancel the pipeline, but success is not guaranteed. Clients can use `PipelineService.GetTrainingPipeline` or other methods to check whether the cancellation succeeded or whether the pipeline completed despite cancellation. On successful cancellation, the TrainingPipeline is not deleted; instead it becomes a pipeline with a `TrainingPipeline.error` value with a `google.rpc.Status.code` of 1, corresponding to `code.CANCELLED`, and `TrainingPipeline.state` is set to `CANCELLED`.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{name}:cancel`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the TrainingPipeline to cancel. Format: `projects/{project}/locations/{location}/trainingPipelines/{trainingPipeline}`

### Request body

The request body must be empty.

### Response body

If successful, the response body is an empty JSON object.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.trainingPipelines.cancel`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
