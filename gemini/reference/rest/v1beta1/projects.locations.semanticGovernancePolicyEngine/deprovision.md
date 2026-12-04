---
title: "Method: semanticGovernancePolicyEngine.deprovision"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.semanticGovernancePolicyEngine/deprovision?hl=zh-cn
---

**Full name**: projects.locations.semanticGovernancePolicyEngine.deprovision

Deprovisions the SemanticGovernancePolicyEngine, tearing down the associated tenant project, GKE cluster, and PSC service attachments. This operation is irreversible.

Returns a long-running operation; poll for completion. The response contains the SemanticGovernancePolicyEngine in DEPROVISIONING state.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{name}:deprovision`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The resource name of the SemanticGovernancePolicyEngine to deprovision. Format: projects/{project}/locations/{location}/semanticGovernancePolicyEngine

### Request body

The request body contains data with the following structure:

Fields

`force`

`boolean`

Optional. If true, the operation bypass checks on current state and force the deprovisioning operation.

### Response body

If successful, the response body contains an instance of `Operation`.
