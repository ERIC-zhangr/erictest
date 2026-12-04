---
title: "Method: locations.asyncRetrieveContexts"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/asyncRetrieveContexts?hl=zh-cn
---

**Full name**: projects.locations.asyncRetrieveContexts

Asynchronous API to retrieves relevant contexts for a query.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}:asyncRetrieveContexts`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Location from which to retrieve RagContexts. The users must have permission to make a call in the project. Format: `projects/{project}/locations/{location}`.

### Request body

The request body contains data with the following structure:

Fields

`query`

`object (RagQuery)`

Required. Single RAG retrieve query.

`tools[]`

`object (Tool)`

Optional. The tools to use for locations.askContexts.

### Response body

If successful, the response body contains an instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.ragCorpora.list`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
