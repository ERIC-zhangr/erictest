---
title: "Method: metadataSchemas.get"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.metadataSchemas/get?hl=zh-cn
---

**Full name**: projects.locations.metadataStores.metadataSchemas.get

Retrieves a specific MetadataSchema.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The resource name of the MetadataSchema to retrieve. Format: `projects/{project}/locations/{location}/metadataStores/{metadatastore}/metadataSchemas/{metadataschema}`

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `MetadataSchema`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.metadataSchemas.get`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
