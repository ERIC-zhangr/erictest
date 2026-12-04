---
title: "Method: ragDataSchemas.get"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragDataSchemas/get?hl=zh-cn
---

**Full name**: projects.locations.ragCorpora.ragDataSchemas.get

Gets a RagDataSchema.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the RagDataSchema resource. Format: `projects/{project}/locations/{location}/ragCorpora/{ragCorpus}/ragDataSchemas/{ragDataSchema}`

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `RagDataSchema`.
