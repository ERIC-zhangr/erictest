---
title: "Method: contexts.purge"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts/purge?hl=zh-cn
---

**Full name**: projects.locations.metadataStores.contexts.purge

Purges Contexts.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/contexts:purge`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The metadata store to purge Contexts from. Format: `projects/{project}/locations/{location}/metadataStores/{metadatastore}`

### Request body

The request body contains data with the following structure:

Fields

`filter`

`string`

Required. A required filter matching the Contexts to be purged. E.g., `update_time <= 2020-11-19T11:30:00-04:00`.

`force`

`boolean`

Optional. Flag to indicate to actually perform the purge. If `force` is set to false, the method will return a sample of Context names that would be deleted.

### Response body

If successful, the response body contains an instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.contexts.delete`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
