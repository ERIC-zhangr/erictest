---
title: "Method: modelMonitors.delete"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/delete?hl=zh-cn
---

**Full name**: projects.locations.modelMonitors.delete

Deletes a ModelMonitor.

### Endpoint

                delete

`https://{service-endpoint}/v1beta1/{name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the ModelMonitor resource to be deleted. Format: `projects/{project}/locations/{location}/modelMonitords/{modelMonitor}`

### Query parameters

`force`

`boolean`

Optional. Force delete the model monitor with schedules.

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.modelMonitors.delete`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
