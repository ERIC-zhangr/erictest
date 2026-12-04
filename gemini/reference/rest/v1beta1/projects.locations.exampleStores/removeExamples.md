---
title: "Method: exampleStores.removeExamples"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.exampleStores/removeExamples?hl=zh-cn
---

**Full name**: projects.locations.exampleStores.removeExamples

Remove Examples from the Example Store.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{exampleStore}:removeExamples`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`exampleStore`

`string`

Required. The name of the ExampleStore resource that the examples should be removed from. Format: `projects/{project}/locations/{location}/exampleStores/{exampleStore}`

### Request body

The request body contains data with the following structure:

Fields

`exampleIds[]`

`string`

Optional. Example IDs to remove. If both metadata filters and Example IDs are specified, the metadata filters will be applied to the specified examples in order to identify which should be removed.

`metadata_filter`

`Union type`

The metadata filters that will be used to select which examples should be removed. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`storedContentsExampleFilter`

`object (StoredContentsExampleFilter)`

The metadata filters for StoredContentsExamples.

End of mutually exclusive fields.

### Response body

Response message for `ExampleStoreService.RemoveExamples`.

If successful, the response body contains data with the following structure:

Fields

`exampleIds[]`

`string`

The IDs for the removed examples.

| JSON representation |
| --- |
| ``` { "exampleIds": [ string ] } ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `exampleStore` resource:

- `aiplatform.exampleStores.writeExample`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
