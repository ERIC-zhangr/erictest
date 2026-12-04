---
title: "Method: responses.delete"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.v1.responses/delete?hl=zh-cn
---

**Full name**: projects.locations.publishers.v1.responses.delete

Deletes the response from the endpoint.

### Endpoint

                delete

`https://{service-endpoint}/v1beta1/{name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the Response resource to be deleted. Format: `projects/{project}/locations/{location}/endpoints/{endpoint}/responses/{response}`

### Request body

The request body must be empty.

### Response body

If successful, the response is a generic HTTP response whose format is defined by the method.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.responses.delete`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
