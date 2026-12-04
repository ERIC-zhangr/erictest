---
title: "Method: datasets.assemble"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/assemble?hl=zh-cn
---

**Full name**: projects.locations.datasets.assemble

Assembles each row of a multimodal dataset and writes the result into a BigQuery table.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{name}:assemble`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the Dataset resource (used only for MULTIMODAL datasets). Format: `projects/{project}/locations/{location}/datasets/{dataset}`

### Request body

The request body contains data with the following structure:

Fields

`geminiRequestReadConfig`

`object (GeminiRequestReadConfig)`

Optional. The read config for the dataset.

### Response body

If successful, the response body contains an instance of `Operation`.
