---
title: "Method: studies.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies/create?hl=zh-cn
---

**Full name**: projects.locations.studies.create

Creates a Study. A resource name will be generated after creation of the Study.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/studies`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Location to create the CustomJob in. Format: `projects/{project}/locations/{location}`

### Request body

The request body contains an instance of `Study`.

### Response body

If successful, the response body contains a newly created instance of `Study`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.studies.create`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
