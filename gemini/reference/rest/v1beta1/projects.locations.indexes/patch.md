---
title: "Method: indexes.patch"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes/patch?hl=zh-cn
---

**Full name**: projects.locations.indexes.patch

Updates an Index.

### Endpoint

                patch

`https://{service-endpoint}/v1beta1/{index.name}`

`PATCH https://{service-endpoint}/v1beta1/{index.name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`index.name`

`string`

Output only. The resource name of the Index.

### Query parameters

`updateMask`

`string (FieldMask format)`

The update mask applies to the resource. For the `FieldMask` definition, see `google.protobuf.FieldMask`.

This is a comma-separated list of fully qualified names of fields. Example: `"user.displayName,photo"`.

### Request body

The request body contains an instance of `Index`.

### Response body

If successful, the response body contains an instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.indexes.update`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
