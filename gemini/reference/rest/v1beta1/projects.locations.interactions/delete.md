---
title: "Method: interactions.delete"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.interactions/delete?hl=zh-cn
---

> This item is deprecated!

**Full name**: projects.locations.interactions.delete

Deletes an interaction.

### Endpoint

                delete

`https://{service-endpoint}/v1beta1/{name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the interaction to delete. Format: interactions/{interaction}

### Request body

The request body must be empty.

### Response body

If successful, the response body is empty.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.interactions.delete`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
