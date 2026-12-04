---
title: "Method: tensorboards.batchRead"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/batchRead?hl=zh-cn
---

**Full name**: projects.locations.tensorboards.batchRead

Reads multiple TensorboardTimeSeries' data. The data point number limit is 1000 for scalars, 100 for tensors and blob references. If the number of data points stored is less than the limit, all data is returned. Otherwise, the number limit of data points is randomly selected from this time series and returned.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{tensorboard}:batchRead`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`tensorboard`

`string`

Required. The resource name of the Tensorboard containing TensorboardTimeSeries to read data from. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}`. The TensorboardTimeSeries referenced by `timeSeries` must be sub resources of this Tensorboard.

### Query parameters

`timeSeries[]`

`string`

Required. The resource names of the TensorboardTimeSeries to read data from. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}/timeSeries/{timeSeries}`

### Request body

The request body must be empty.

### Response body

Response message for `TensorboardService.BatchReadTensorboardTimeSeriesData`.

If successful, the response body contains data with the following structure:

Fields

`timeSeriesData[]`

`object (TimeSeriesData)`

The returned time series data.

| JSON representation |
| --- |
| ``` TimeSeriesData ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `tensorboard` resource:

- `aiplatform.tensorboardTimeSeries.batchRead`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
