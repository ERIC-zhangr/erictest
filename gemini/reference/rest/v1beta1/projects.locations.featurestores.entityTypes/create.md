---
title: "Method: entityTypes.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/create?hl=zh-cn
---

**Full name**: projects.locations.featurestores.entityTypes.create

Creates a new EntityType in a given Featurestore.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/entityTypes`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Featurestore to create EntityTypes. Format: `projects/{project}/locations/{location}/featurestores/{featurestore}`

### Query parameters

`entityTypeId`

`string`

Required. The id to use for the EntityType, which will become the final component of the EntityType's resource name.

This value may be up to 60 characters, and valid characters are `[a-z0-9_]`. The first character cannot be a number.

The value must be unique within a featurestore.

### Request body

The request body contains an instance of `EntityType`.

### Response body

If successful, the response body contains a newly created instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.entityTypes.create`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
