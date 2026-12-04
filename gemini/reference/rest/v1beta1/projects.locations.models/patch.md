---
title: "Method: models.patch"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/patch?hl=zh-cn
---

**Full name**: projects.locations.models.patch

Updates a Model.

### Endpoint

                patch

`https://{service-endpoint}/v1beta1/{model.name}`

`PATCH https://{service-endpoint}/v1beta1/{model.name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`model.name`

`string`

Identifier. The resource name of the Model.

### Query parameters

`updateMask`

`string (FieldMask format)`

Required. The update mask applies to the resource. For the `FieldMask` definition, see `google.protobuf.FieldMask`.

This is a comma-separated list of fully qualified names of fields. Example: `"user.displayName,photo"`.

### Request body

The request body contains an instance of `Model`.

### Response body

If successful, the response body contains an instance of `Model`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.models.update`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
