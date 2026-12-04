---
title: "Method: featurestores.patch"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores/patch?hl=zh-cn
---

**Full name**: projects.locations.featurestores.patch

Updates the parameters of a single Featurestore.

### Endpoint

                patch

`https://{service-endpoint}/v1beta1/{featurestore.name}`

`PATCH https://{service-endpoint}/v1beta1/{featurestore.name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`featurestore.name`

`string`

Output only. name of the Featurestore. Format: `projects/{project}/locations/{location}/featurestores/{featurestore}`

### Query parameters

`updateMask`

`string (FieldMask format)`

Field mask is used to specify the fields to be overwritten in the Featurestore resource by the update. The fields specified in the updateMask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then only the non-empty fields present in the request will be overwritten. Set the updateMask to `*` to override all fields.

Updatable fields:

- `labels`
- `onlineServingConfig.fixed_node_count`
- `onlineServingConfig.scaling`
- `onlineStorageTtlDays`

This is a comma-separated list of fully qualified names of fields. Example: `"user.displayName,photo"`.

### Request body

The request body contains an instance of `Featurestore`.

### Response body

If successful, the response body contains an instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.featurestores.update`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
