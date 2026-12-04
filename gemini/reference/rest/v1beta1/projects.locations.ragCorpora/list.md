---
title: "Method: ragCorpora.list"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora/list?hl=zh-cn
---

**Full name**: projects.locations.ragCorpora.list

Lists RagCorpora in a Location.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{parent}/ragCorpora`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Location from which to list the RagCorpora. Format: `projects/{project}/locations/{location}`

### Query parameters

`pageSize`

`integer`

Optional. The standard list page size. The maximum value is 100. If not specified, a default value of 100 will be used.

`pageToken`

`string`

Optional. The standard list page token. Typically obtained via `ListRagCorporaResponse.next_page_token` of the previous `VertexRagDataService.ListRagCorpora` call.

### Request body

The request body must be empty.

### Response body

Response message for `VertexRagDataService.ListRagCorpora`.

If successful, the response body contains data with the following structure:

Fields

`ragCorpora[]`

`object (RagCorpus)`

List of RagCorpora in the requested page.

`nextPageToken`

`string`

A token to retrieve the next page of results. Pass to `ListRagCorporaRequest.page_token` to obtain that page.

| JSON representation |
| --- |
| ``` RagCorpus ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.ragCorpora.list`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
