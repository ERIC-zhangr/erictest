---
title: "Method: trials.stop"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials/stop?hl=zh-cn
---

**Full name**: projects.locations.studies.trials.stop

Stops a Trial.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{name}:stop`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The Trial's name. Format: `projects/{project}/locations/{location}/studies/{study}/trials/{trial}`

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `Trial`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.trials.update`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
