---
title: "Method: runs.batchCreate"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs/batchCreate?hl=zh-cn
---

**Full name**: projects.locations.tensorboards.experiments.runs.batchCreate

Batch create TensorboardRuns.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/runs:batchCreate`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the TensorboardExperiment to create the TensorboardRuns in. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}` The parent field in the CreateTensorboardRunRequest messages must match this field.

### Request body

The request body contains data with the following structure:

Fields

`requests[]`

`object (CreateTensorboardRunRequest)`

Required. The request message specifying the TensorboardRuns to create. A maximum of 1000 TensorboardRuns can be created in a batch.

### Response body

Response message for `TensorboardService.BatchCreateTensorboardRuns`.

If successful, the response body contains data with the following structure:

Fields

`tensorboardRuns[]`

`object (TensorboardRun)`

The created TensorboardRuns.

| JSON representation |
| --- |
| ``` TensorboardRun ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.tensorboardRuns.batchCreate`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).

## CreateTensorboardRunRequest

Request message for `TensorboardService.CreateTensorboardRun`.

Fields

`parent`

`string`

Required. The resource name of the TensorboardExperiment to create the TensorboardRun in. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}`

`tensorboardRun`

`object (TensorboardRun)`

Required. The TensorboardRun to create.

`tensorboardRunId`

`string`

Required. The id to use for the Tensorboard run, which becomes the final component of the Tensorboard run's resource name.

This value should be 1-128 characters, and valid characters are `/[a-z][0-9]-/`.

| JSON representation |
| --- |
| ``` TensorboardRun ``` |
