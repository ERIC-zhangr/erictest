---
title: "Method: executions.patch"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.executions/patch?hl=zh-cn
---

**Full name**: projects.locations.metadataStores.executions.patch

Updates a stored Execution.

### Endpoint

                patch

`https://{service-endpoint}/v1beta1/{execution.name}`

`PATCH https://{service-endpoint}/v1beta1/{execution.name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`execution.name`

`string`

Output only. The resource name of the Execution.

### Query parameters

`updateMask`

`string (FieldMask format)`

Optional. A FieldMask indicating which fields should be updated.

This is a comma-separated list of fully qualified names of fields. Example: `"user.displayName,photo"`.

`allowMissing`

`boolean`

If set to true, and the `Execution` is not found, a new `Execution` is created.

### Request body

The request body contains an instance of `Execution`.

### Response body

If successful, the response body contains an instance of `Execution`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.executions.update`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
