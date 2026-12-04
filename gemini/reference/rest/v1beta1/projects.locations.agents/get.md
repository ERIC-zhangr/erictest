---
title: "Method: agents.get"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.agents/get?hl=zh-cn
---

**Full name**: projects.locations.agents.get

Retrieves an agent.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The resource name of the agent to retrieve. Format: `projects/{project}/locations/{location}/agents/{agent}`.

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `Agent`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.agents.get`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
