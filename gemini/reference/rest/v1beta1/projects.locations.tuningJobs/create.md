---
title: "Method: tuningJobs.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/create?hl=zh-cn
---

**Full name**: projects.locations.tuningJobs.create

Creates a tuning job. A created tuning job will be subsequently executed to start the model tuning process.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/tuningJobs`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the location to create the tuning job in. Format: `projects/{project}/locations/{location}`

### Request body

The request body contains an instance of `TuningJob`.

### Response body

If successful, the response body contains a newly created instance of `TuningJob`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.tuningJobs.create`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
