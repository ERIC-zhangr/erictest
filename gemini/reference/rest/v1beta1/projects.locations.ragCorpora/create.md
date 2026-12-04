---
title: "Method: ragCorpora.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora/create?hl=zh-cn
---

**Full name**: projects.locations.ragCorpora.create

Creates a RagCorpus.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/ragCorpora`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Location to create the RagCorpus in. Format: `projects/{project}/locations/{location}`

### Request body

The request body contains an instance of `RagCorpus`.

### Response body

If successful, the response body contains a newly created instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.ragCorpora.create`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
