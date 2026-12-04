---
title: "Method: extensions.import"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions/import?hl=zh-cn
---

**Full name**: projects.locations.extensions.import

Imports an Extension.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/extensions:import`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Location to import the Extension in. Format: `projects/{project}/locations/{location}`

### Request body

The request body contains an instance of `Extension`.

### Response body

If successful, the response body contains an instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.extensions.import`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
