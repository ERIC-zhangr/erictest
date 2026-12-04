---
title: "Method: nasJobs.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs/create?hl=zh-cn
---

**Full name**: projects.locations.nasJobs.create

Creates a NasJob

### Endpoint

                post

`https://{service-endpoint}/v1/{parent}/nasJobs`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Location to create the NasJob in. Format: `projects/{project}/locations/{location}`

### Request body

The request body contains an instance of `NasJob`.

### Response body

If successful, the response body contains a newly created instance of `NasJob`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.nasJobs.create`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
