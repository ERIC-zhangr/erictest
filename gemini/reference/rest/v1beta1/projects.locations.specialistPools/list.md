---
title: "Method: specialistPools.list"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.specialistPools/list?hl=zh-cn
---

**Full name**: projects.locations.specialistPools.list

Lists SpecialistPools in a Location.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{parent}/specialistPools`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The name of the SpecialistPool's parent resource. Format: `projects/{project}/locations/{location}`

### Query parameters

`pageSize`

`integer`

The standard list page size.

`pageToken`

`string`

The standard list page token. Typically obtained by `ListSpecialistPoolsResponse.next_page_token` of the previous `SpecialistPoolService.ListSpecialistPools` call. Return first page if empty.

`readMask`

`string (FieldMask format)`

Mask specifying which fields to read. FieldMask represents a set of

This is a comma-separated list of fully qualified names of fields. Example: `"user.displayName,photo"`.

### Request body

The request body must be empty.

### Response body

Response message for `SpecialistPoolService.ListSpecialistPools`.

If successful, the response body contains data with the following structure:

Fields

`specialistPools[]`

`object (SpecialistPool)`

A list of SpecialistPools that matches the specified filter in the request.

`nextPageToken`

`string`

The standard List next-page token.

| JSON representation |
| --- |
| ``` SpecialistPool ``` |

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.specialistPools.list`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
