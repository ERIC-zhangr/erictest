---
title: "Method: persistentResources.reboot"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.persistentResources/reboot?hl=zh-cn
---

**Full name**: projects.locations.persistentResources.reboot

Reboots a PersistentResource.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{name}:reboot`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the PersistentResource resource. Format: `projects/{project_id_or_number}/locations/{locationId}/persistentResources/{persistentResourceId}`

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `Operation`.
