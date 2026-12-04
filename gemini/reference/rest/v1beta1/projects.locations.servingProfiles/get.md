---
title: "Method: servingProfiles.get"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.servingProfiles/get?hl=zh-cn
---

**Full name**: projects.locations.servingProfiles.get

Gets a ServingProfile.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the ServingProfile resource. Format: `projects/{project}/locations/{location}/servingProfiles/{servingProfile}`

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `ServingProfile`.
