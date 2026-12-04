---
title: "Method: deploymentResourcePools.patch"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.deploymentResourcePools/patch?hl=zh-cn
---

**Full name**: projects.locations.deploymentResourcePools.patch

Update a DeploymentResourcePool.

### Endpoint

                patch

`https://{service-endpoint}/v1beta1/{deploymentResourcePool.name}`

`PATCH https://{service-endpoint}/v1beta1/{deploymentResourcePool.name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`deploymentResourcePool.name`

`string`

Immutable. The resource name of the DeploymentResourcePool. Format: `projects/{project}/locations/{location}/deploymentResourcePools/{deploymentResourcePool}`

### Query parameters

`updateMask`

`string (FieldMask format)`

Required. The list of fields to update.

This is a comma-separated list of fully qualified names of fields. Example: `"user.displayName,photo"`.

### Request body

The request body contains an instance of `DeploymentResourcePool`.

### Response body

If successful, the response body contains an instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.deploymentResourcePools.update`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
