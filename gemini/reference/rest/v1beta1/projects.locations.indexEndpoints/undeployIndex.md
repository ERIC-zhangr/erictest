---
title: "Method: indexEndpoints.undeployIndex"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexEndpoints/undeployIndex?hl=zh-cn
---

**Full name**: projects.locations.indexEndpoints.undeployIndex

Undeploys an Index from an IndexEndpoint, removing a DeployedIndex from it, and freeing all resources it's using.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{indexEndpoint}:undeployIndex`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`indexEndpoint`

`string`

Required. The name of the IndexEndpoint resource from which to undeploy an Index. Format: `projects/{project}/locations/{location}/indexEndpoints/{indexEndpoint}`

### Request body

The request body contains data with the following structure:

Fields

`deployedIndexId`

`string`

Required. The id of the DeployedIndex to be undeployed from the IndexEndpoint.

### Response body

If successful, the response body contains an instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `indexEndpoint` resource:

- `aiplatform.indexEndpoints.undeploy`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
