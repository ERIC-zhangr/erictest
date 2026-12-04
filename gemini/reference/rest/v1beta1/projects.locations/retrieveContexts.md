---
title: "Method: locations.retrieveContexts"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/retrieveContexts?hl=zh-cn
---

**Full name**: projects.locations.retrieveContexts

Retrieves relevant contexts for a query.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}:retrieveContexts`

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

`data_source`

`Union type`

Data Source to retrieve contexts. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`vertexRagStore`

`object (VertexRagStore)`

The data source for Vertex RagStore.

End of mutually exclusive fields.

### Response body

Response message for `VertexRagService.RetrieveContexts`.

If successful, the response body contains data with the following structure:

Fields

`contexts`

`object (RagContexts)`

The contexts of the query.

| JSON representation |
| --- |
| ``` RagContexts ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.ragCorpora.get`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).

## VertexRagStore

The data source for Vertex RagStore.

Fields

`ragCorpora[](deprecated)`

`string`

> This item is deprecated!

Optional. Deprecated. Please use ragResources to specify the data source.

`ragResources[]`

`object (RagResource)`

Optional. The representation of the rag source. It can be used to specify corpus only or ragfiles. Currently only support one corpus or multiple files from one corpus. In the future we may open up multiple corpora support.

`vectorDistanceThreshold(deprecated)`

`number`

> This item is deprecated!

Optional. Only return contexts with vector distance smaller than the threshold.

| JSON representation |
| --- |
| ``` RagResource ``` |

## RagResource

The definition of the Rag resource.

Fields

`ragCorpus`

`string`

Optional. RagCorpora resource name. Format: `projects/{project}/locations/{location}/ragCorpora/{ragCorpus}`

`ragFileIds[]`

`string`

Optional. ragFileId. The files should be in the same ragCorpus set in ragCorpus field.

| JSON representation |
| --- |
| ``` { "ragCorpus": string, "ragFileIds": [ string ] } ``` |
