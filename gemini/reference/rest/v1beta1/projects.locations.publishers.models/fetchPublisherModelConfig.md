---
title: "Method: models.fetchPublisherModelConfig"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/fetchPublisherModelConfig?hl=zh-cn
---

**Full name**: projects.locations.publishers.models.fetchPublisherModelConfig

Fetches the configs of publisher models.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{name}:fetchPublisherModelConfig`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the publisher model, in the format of `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}`.

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `PublisherModelConfig`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.endpoints.fetchPublisherModelConfig`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
