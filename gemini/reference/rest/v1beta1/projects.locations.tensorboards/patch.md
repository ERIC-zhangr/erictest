---
title: "Method: tensorboards.patch"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/patch?hl=zh-cn
---

**Full name**: projects.locations.tensorboards.patch

Updates a Tensorboard.

### Endpoint

                patch

`https://{service-endpoint}/v1beta1/{tensorboard.name}`

`PATCH https://{service-endpoint}/v1beta1/{tensorboard.name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`tensorboard.name`

`string`

Output only. name of the Tensorboard. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}`

### Query parameters

`updateMask`

`string (FieldMask format)`

Required. Field mask is used to specify the fields to be overwritten in the Tensorboard resource by the update. The fields specified in the updateMask are relative to the resource, not the full request. A field is overwritten if it's in the mask. If the user does not provide a mask then all fields are overwritten if new values are specified.

This is a comma-separated list of fully qualified names of fields. Example: `"user.displayName,photo"`.

### Request body

The request body contains an instance of `Tensorboard`.

### Response body

If successful, the response body contains an instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.tensorboards.update`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
