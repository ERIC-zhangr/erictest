---
title: "Method: executions.delete"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.executions/delete?hl=zh-cn
---

**Full name**: projects.locations.metadataStores.executions.delete

Deletes an Execution.

### Endpoint

                delete

`https://{service-endpoint}/v1beta1/{name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The resource name of the Execution to delete. Format: `projects/{project}/locations/{location}/metadataStores/{metadatastore}/executions/{execution}`

### Query parameters

`etag`

`string`

Optional. The etag of the Execution to delete. If this is provided, it must match the server's etag. Otherwise, the request will fail with a FAILED_PRECONDITION.

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.executions.delete`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
