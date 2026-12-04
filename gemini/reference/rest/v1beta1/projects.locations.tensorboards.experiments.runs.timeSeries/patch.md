---
title: "Method: timeSeries.patch"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/patch?hl=zh-cn
---

**Full name**: projects.locations.tensorboards.experiments.runs.timeSeries.patch

Updates a TensorboardTimeSeries.

### Endpoint

                patch

`https://{service-endpoint}/v1beta1/{tensorboardTimeSeries.name}`

`PATCH https://{service-endpoint}/v1beta1/{tensorboardTimeSeries.name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`tensorboardTimeSeries.name`

`string`

Output only. name of the TensorboardTimeSeries.

### Query parameters

`updateMask`

`string (FieldMask format)`

Required. Field mask is used to specify the fields to be overwritten in the TensorboardTimeSeries resource by the update. The fields specified in the updateMask are relative to the resource, not the full request. A field is overwritten if it's in the mask. If the user does not provide a mask then all fields are overwritten if new values are specified.

This is a comma-separated list of fully qualified names of fields. Example: `"user.displayName,photo"`.

### Request body

The request body contains an instance of `TensorboardTimeSeries`.

### Response body

If successful, the response body contains an instance of `TensorboardTimeSeries`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.tensorboardTimeSeries.update`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
