---
title: "Method: nasJobs.get"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs/get?hl=zh-cn
---

**Full name**: projects.locations.nasJobs.get

Gets a NasJob

### Endpoint

                get

`https://{service-endpoint}/v1/{name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the NasJob resource. Format: `projects/{project}/locations/{location}/nasJobs/{nasJob}`

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `NasJob`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.nasJobs.get`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
