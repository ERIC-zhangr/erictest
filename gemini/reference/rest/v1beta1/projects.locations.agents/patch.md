---
title: "Method: agents.patch"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.agents/patch?hl=zh-cn
---

**Full name**: projects.locations.agents.patch

Updates an agent.

### Endpoint

                patch

`https://{service-endpoint}/v1beta1/{agent.name}`

`PATCH https://{service-endpoint}/v1beta1/{agent.name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`agent.name`

`string`

Identifier. The resource name of the agent. Format: `projects/{project}/locations/{location}/agents/{agent}`.

### Query parameters

`updateMask`

`string (FieldMask format)`

Optional. The list of fields to update. If not present, all fields are updated.

This is a comma-separated list of fully qualified names of fields. Example: `"user.displayName,photo"`.

### Request body

The request body contains an instance of `Agent`.

### Response body

If successful, the response body contains an instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.agents.update`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
