---
title: "Method: studies.delete"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies/delete?hl=zh-cn
---

**Full name**: projects.locations.studies.delete

Deletes a Study.

### Endpoint

                delete

`https://{service-endpoint}/v1beta1/{name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the Study resource to be deleted. Format: `projects/{project}/locations/{location}/studies/{study}`

### Request body

The request body must be empty.

### Response body

If successful, the response body is an empty JSON object.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.studies.delete`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
