---
title: "Method: skills.get"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills/get?hl=zh-cn
---

**Full name**: projects.locations.skills.get

Get a Skill.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The resource name of the Skill to retrieve. Format: `projects/{project}/locations/{location}/skills/{skill}`

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `Skill`.
