---
title: "Method: skills.patch"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills/patch?hl=zh-cn
---

**Full name**: projects.locations.skills.patch

Update a Skill.

### Endpoint

                patch

`https://{service-endpoint}/v1beta1/{skill.name}`

`PATCH https://{service-endpoint}/v1beta1/{skill.name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`skill.name`

`string`

Identifier. The resource name of the Skill. Format: `projects/{project}/locations/{location}/skills/{skill}`

### Query parameters

`updateMask`

`string (FieldMask format)`

Optional. Mask specifying which fields to update.

This is a comma-separated list of fully qualified names of fields. Example: `"user.displayName,photo"`.

### Request body

The request body contains an instance of `Skill`.

### Response body

If successful, the response body contains an instance of `Operation`.
