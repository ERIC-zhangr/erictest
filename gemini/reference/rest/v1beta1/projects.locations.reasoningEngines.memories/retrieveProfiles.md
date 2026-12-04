---
title: "Method: memories.retrieveProfiles"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.memories/retrieveProfiles?hl=zh-cn
---

**Full name**: projects.locations.reasoningEngines.memories.retrieveProfiles

Retrieves profiles.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/memories:retrieveProfiles`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the ReasoningEngine to retrieve profiles from. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### Request body

The request body contains data with the following structure:

Fields

`scope`

`map (key: string, value: string)`

Required. The scope of the profiles to retrieve.

### Response body

If successful, the response body contains an instance of `RetrieveProfilesResponse`.
