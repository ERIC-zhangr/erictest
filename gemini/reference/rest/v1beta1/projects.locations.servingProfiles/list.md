---
title: "Method: servingProfiles.list"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.servingProfiles/list?hl=zh-cn
---

**Full name**: projects.locations.servingProfiles.list

Lists ServingProfiles in a Location.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{parent}/servingProfiles`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Location to list the ServingProfiles from. Format: `projects/{project}/locations/{location}`

### Query parameters

`pageSize`

`integer`

Optional. The standard list page size. If unspecified, at most 100 ServingProfiles will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000.

`pageToken`

`string`

Optional. The standard list page token.

### Request body

The request body must be empty.

### Response body

Response message for `ServingProfileService.ListServingProfiles`.

If successful, the response body contains data with the following structure:

Fields

`servingProfiles[]`

`object (ServingProfile)`

Output only. A list of ServingProfiles.

`nextPageToken`

`string`

Output only. A token to retrieve the next page of results.

| JSON representation |
| --- |
| ``` ServingProfile ``` |
