---
title: "Method: semanticGovernancePolicies.list"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.semanticGovernancePolicies/list?hl=zh-cn
---

**Full name**: projects.locations.semanticGovernancePolicies.list

Lists SemanticGovernancePolicies in a given location.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{parent}/semanticGovernancePolicies`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Location from which to list the SemanticGovernancePolicies. Format: `projects/{project}/locations/{location}`

### Query parameters

`pageSize`

`integer`

Optional. The list page size. If zero, a default page size of 10 is used.

`pageToken`

`string`

Optional. The standard list page token.

### Request body

The request body must be empty.

### Response body

Response message for SemanticGovernancePolicyService.ListSemanticGovernancePolicies.

If successful, the response body contains data with the following structure:

Fields

`semanticGovernancePolicies[]`

`object (SemanticGovernancePolicy)`

The list of SemanticGovernancePolicies.

`nextPageToken`

`string`

A token to retrieve the next page of results. Pass to `ListSemanticGovernancePoliciesRequest.page_token` to obtain that page.

| JSON representation |
| --- |
| ``` SemanticGovernancePolicy ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.semanticGovernancePolicies.list`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
