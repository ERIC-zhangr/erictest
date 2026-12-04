---
title: "Method: exampleStores.patch"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/patch?hl=zh-cn
---

**Full name**: projects.locations.exampleStores.patch

Update an ExampleStore.

### Endpoint

                patch

`https://{service-endpoint}/v1beta1/{exampleStore.name}`

`PATCH https://{service-endpoint}/v1beta1/{exampleStore.name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`exampleStore.name`

`string`

Identifier. The resource name of the ExampleStore. This is a unique identifier. Format: projects/{project}/locations/{location}/exampleStores/{exampleStore}

### Query parameters

`updateMask`

`string (FieldMask format)`

Optional. Mask specifying which fields to update. Supported fields:

- `displayName`
- `description`

This is a comma-separated list of fully qualified names of fields. Example: `"user.displayName,photo"`.

### Request body

The request body contains an instance of `ExampleStore`.

### Response body

If successful, the response body contains an instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.exampleStores.update`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
