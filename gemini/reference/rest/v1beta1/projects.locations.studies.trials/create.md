---
title: "Method: trials.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials/create?hl=zh-cn
---

**Full name**: projects.locations.studies.trials.create

Adds a user provided Trial to a Study.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/trials`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Study to create the Trial in. Format: `projects/{project}/locations/{location}/studies/{study}`

### Request body

The request body contains an instance of `Trial`.

### Response body

If successful, the response body contains a newly created instance of `Trial`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.trials.create`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
