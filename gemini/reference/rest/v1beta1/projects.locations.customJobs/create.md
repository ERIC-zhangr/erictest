---
title: "Method: customJobs.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.customJobs/create?hl=zh-cn
---

**Full name**: projects.locations.customJobs.create

Creates a CustomJob. A created CustomJob right away will be attempted to be run.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/customJobs`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Location to create the CustomJob in. Format: `projects/{project}/locations/{location}`

### Request body

The request body contains an instance of `CustomJob`.

### Response body

If successful, the response body contains a newly created instance of `CustomJob`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.customJobs.create`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
