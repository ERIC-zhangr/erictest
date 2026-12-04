---
title: "Method: ragCorpora.patch"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora/patch?hl=zh-cn
---

**Full name**: projects.locations.ragCorpora.patch

Updates a RagCorpus.

### Endpoint

                patch

`https://{service-endpoint}/v1beta1/{ragCorpus.name}`

`PATCH https://{service-endpoint}/v1beta1/{ragCorpus.name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`ragCorpus.name`

`string`

Output only. The resource name of the RagCorpus.

### Request body

The request body contains an instance of `RagCorpus`.

### Response body

If successful, the response body contains an instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.ragCorpora.update`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
