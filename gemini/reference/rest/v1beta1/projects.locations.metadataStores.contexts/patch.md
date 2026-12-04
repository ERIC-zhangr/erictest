---
title: "Method: contexts.patch"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts/patch?hl=zh-cn
---

**Full name**: projects.locations.metadataStores.contexts.patch

Updates a stored Context.

### Endpoint

                patch

`https://{service-endpoint}/v1beta1/{context.name}`

`PATCH https://{service-endpoint}/v1beta1/{context.name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`context.name`

`string`

Immutable. The resource name of the Context.

### Query parameters

`updateMask`

`string (FieldMask format)`

Optional. A FieldMask indicating which fields should be updated.

This is a comma-separated list of fully qualified names of fields. Example: `"user.displayName,photo"`.

`allowMissing`

`boolean`

If set to true, and the `Context` is not found, a new `Context` is created.

### Request body

The request body contains an instance of `Context`.

### Response body

If successful, the response body contains an instance of `Context`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.contexts.update`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
