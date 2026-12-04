---
title: "Method: endpoints.mutateDeployedModel"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/mutateDeployedModel?hl=zh-cn
---

**Full name**: projects.locations.endpoints.mutateDeployedModel

Updates an existing deployed model. Updatable fields include `minReplicaCount`, `maxReplicaCount`, `requiredReplicaCount`, `autoscalingMetricSpecs`, `disableContainerLogging` (v1 only), and `enableContainerLogging` (v1beta1 only).

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{endpoint}:mutateDeployedModel`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`endpoint`

`string`

Required. The name of the Endpoint resource into which to mutate a DeployedModel. Format: `projects/{project}/locations/{location}/endpoints/{endpoint}`

### Request body

The request body contains data with the following structure:

Fields

`deployedModel`

`object (DeployedModel)`

Required. The DeployedModel to be mutated within the Endpoint. Only the following fields can be mutated:

- `minReplicaCount` in either `DedicatedResources` or `AutomaticResources`
- `maxReplicaCount` in either `DedicatedResources` or `AutomaticResources`
- `requiredReplicaCount` in `DedicatedResources`
- `autoscalingMetricSpecs`
- `disableContainerLogging` (v1 only)
- `enableContainerLogging` (v1beta1 only)
- `scaleToZeroSpec` in `DedicatedResources` (v1beta1 only)
- `initialReplicaCount` in `DedicatedResources` (v1beta1 only)

`updateMask`

`string (FieldMask format)`

Required. The update mask applies to the resource. See `google.protobuf.FieldMask`.

This is a comma-separated list of fully qualified names of fields. Example: `"user.displayName,photo"`.

### Response body

If successful, the response body contains an instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `endpoint` resource:

- `aiplatform.endpoints.deploy`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
