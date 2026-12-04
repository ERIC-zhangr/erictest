---
title: "Method: locations.getSemanticGovernancePolicyEngine"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/getSemanticGovernancePolicyEngine?hl=zh-cn
---

**Full name**: projects.locations.getSemanticGovernancePolicyEngine

Gets a SemanticGovernancePolicyEngine.

A SemanticGovernancePolicyEngine is a singleton resource that is created when its parent is created, and deleted when its parent is deleted. This method retrieves the current state of the Semantic Governance Policy Engine.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The resource name of the SemanticGovernancePolicyEngine to retrieve. Format: projects/{project}/locations/{location}/semanticGovernancePolicyEngine

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `SemanticGovernancePolicyEngine`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.semanticGovernancePolicyEngine.get`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
