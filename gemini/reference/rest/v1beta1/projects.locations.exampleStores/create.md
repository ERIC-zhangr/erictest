---
title: "Method: exampleStores.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/create?hl=zh-cn
---

**Full name**: projects.locations.exampleStores.create

Create an ExampleStore.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/exampleStores`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Location to create the ExampleStore in. Format: `projects/{project}/locations/{location}`

### Request body

The request body contains an instance of `ExampleStore`.

### Response body

If successful, the response body contains a newly created instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.exampleStores.create`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
