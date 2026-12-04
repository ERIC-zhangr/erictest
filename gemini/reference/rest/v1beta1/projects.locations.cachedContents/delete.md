---
title: "Method: cachedContents.delete"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.cachedContents/delete?hl=zh-cn
---

**Full name**: projects.locations.cachedContents.delete

Deletes cached content

### Endpoint

                delete

`https://{service-endpoint}/v1beta1/{name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The resource name referring to the cached content

### Request body

The request body must be empty.

### Response body

If successful, the response body is an empty JSON object.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.cachedContents.delete`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
