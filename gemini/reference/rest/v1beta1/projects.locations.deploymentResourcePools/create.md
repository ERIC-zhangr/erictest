---
title: "Method: deploymentResourcePools.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.deploymentResourcePools/create?hl=zh-cn
---

**Full name**: projects.locations.deploymentResourcePools.create

Create a DeploymentResourcePool.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/deploymentResourcePools`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The parent location resource where this DeploymentResourcePool will be created. Format: `projects/{project}/locations/{location}`

### Request body

The request body contains data with the following structure:

Fields

`deploymentResourcePool`

`object (DeploymentResourcePool)`

Required. The DeploymentResourcePool to create.

`deploymentResourcePoolId`

`string`

Required. The id to use for the DeploymentResourcePool, which will become the final component of the DeploymentResourcePool's resource name.

The maximum length is 63 characters, and valid characters are `/^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$/`.

### Response body

If successful, the response body contains a newly created instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.deploymentResourcePools.create`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
