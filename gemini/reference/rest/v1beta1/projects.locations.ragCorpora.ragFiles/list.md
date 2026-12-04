---
title: "Method: ragFiles.list"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles/list?hl=zh-cn
---

**Full name**: projects.locations.ragCorpora.ragFiles.list

Lists RagFiles in a RagCorpus.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{parent}/ragFiles`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the RagCorpus from which to list the RagFiles. Format: `projects/{project}/locations/{location}/ragCorpora/{ragCorpus}`

### Query parameters

`pageSize`

`integer`

Optional. The standard list page size. The maximum value is 100. If not specified, a default value of 100 will be used.

`pageToken`

`string`

Optional. The standard list page token. Typically obtained via `ListRagFilesResponse.next_page_token` of the previous `VertexRagDataService.ListRagFiles` call.

### Request body

The request body must be empty.

### Response body

Response message for `VertexRagDataService.ListRagFiles`.

If successful, the response body contains data with the following structure:

Fields

`ragFiles[]`

`object (RagFile)`

List of RagFiles in the requested page.

`nextPageToken`

`string`

A token to retrieve the next page of results. Pass to `ListRagFilesRequest.page_token` to obtain that page.

| JSON representation |
| --- |
| ``` RagFile ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.ragFiles.list`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
