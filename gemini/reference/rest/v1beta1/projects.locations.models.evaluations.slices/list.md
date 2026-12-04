---
title: "Method: slices.list"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models.evaluations.slices/list?hl=zh-cn
---

**Full name**: projects.locations.models.evaluations.slices.list

Lists ModelEvaluationSlices in a ModelEvaluation.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{parent}/slices`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the ModelEvaluation to list the ModelEvaluationSlices from. Format: `projects/{project}/locations/{location}/models/{model}/evaluations/{evaluation}`

### Query parameters

`filter`

`string`

The standard list filter.

- `slice.dimension` - for =.

`pageSize`

`integer`

The standard list page size.

`pageToken`

`string`

The standard list page token. Typically obtained via `ListModelEvaluationSlicesResponse.next_page_token` of the previous `ModelService.ListModelEvaluationSlices` call.

`readMask`

`string (FieldMask format)`

Mask specifying which fields to read.

This is a comma-separated list of fully qualified names of fields. Example: `"user.displayName,photo"`.

### Request body

The request body must be empty.

### Response body

Response message for `ModelService.ListModelEvaluationSlices`.

If successful, the response body contains data with the following structure:

Fields

`modelEvaluationSlices[]`

`object (ModelEvaluationSlice)`

List of ModelEvaluations in the requested page.

`nextPageToken`

`string`

A token to retrieve next page of results. Pass to `ListModelEvaluationSlicesRequest.page_token` to obtain that page.

| JSON representation |
| --- |
| ``` ModelEvaluationSlice ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.modelEvaluationSlices.list`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
