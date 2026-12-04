---
title: "Method: ragMetadata.patch"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata/patch?hl=zh-cn
---

**Full name**: projects.locations.ragCorpora.ragFiles.ragMetadata.patch

Updates a RagMetadata.

### Endpoint

                patch

`https://{service-endpoint}/v1beta1/{ragMetadata.name}`

`PATCH https://{service-endpoint}/v1beta1/{ragMetadata.name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`ragMetadata.name`

`string`

Identifier. Resource name of the RagMetadata. Format: `projects/{project}/locations/{location}/ragCorpora/{ragCorpus}/ragFiles/{ragFile}/ragMetadata/{ragMetadata}`

### Request body

The request body contains an instance of `RagMetadata`.

### Response body

If successful, the response body contains an instance of `RagMetadata`.
