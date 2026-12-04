---
title: "Method: featureGroups.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups/create?hl=zh-cn
---

**Full name**: projects.locations.featureGroups.create

Creates a new FeatureGroup in a given project and location.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/featureGroups`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Location to create FeatureGroups. Format: `projects/{project}/locations/{location}`

### Query parameters

`featureGroupId`

`string`

Required. The id to use for this FeatureGroup, which will become the final component of the FeatureGroup's resource name.

This value may be up to 128 characters, and valid characters are `[a-z0-9_]`. The first character cannot be a number.

The value must be unique within the project and location.

### Request body

The request body contains an instance of `FeatureGroup`.

### Response body

If successful, the response body contains a newly created instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.featureGroups.create`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
