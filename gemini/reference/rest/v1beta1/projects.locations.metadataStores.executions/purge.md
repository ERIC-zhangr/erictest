---
title: "Method: executions.purge"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.executions/purge?hl=zh-cn
---

**Full name**: projects.locations.metadataStores.executions.purge

Purges Executions.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/executions:purge`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The metadata store to purge Executions from. Format: `projects/{project}/locations/{location}/metadataStores/{metadatastore}`

### Request body

The request body contains data with the following structure:

Fields

`filter`

`string`

Required. A required filter matching the Executions to be purged. E.g., `updateTime <= 2020-11-19T11:30:00-04:00`.

`force`

`boolean`

Optional. Flag to indicate to actually perform the purge. If `force` is set to false, the method will return a sample of Execution names that would be deleted.

### Response body

If successful, the response body contains an instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.executions.delete`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
