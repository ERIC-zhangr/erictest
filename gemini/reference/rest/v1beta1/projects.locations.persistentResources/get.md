---
title: "Method: persistentResources.get"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.persistentResources/get?hl=zh-cn
---

**Full name**: projects.locations.persistentResources.get

Gets a PersistentResource.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the PersistentResource resource. Format: `projects/{project_id_or_number}/locations/{locationId}/persistentResources/{persistentResourceId}`

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `PersistentResource`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.persistentResources.get`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
