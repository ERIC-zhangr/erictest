---
title: "Method: studies.lookup"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies/lookup?hl=zh-cn
---

**Full name**: projects.locations.studies.lookup

Looks a study up using the user-defined displayName field instead of the fully qualified resource name.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/studies:lookup`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the Location to get the Study from. Format: `projects/{project}/locations/{location}`

### Request body

The request body contains data with the following structure:

Fields

`displayName`

`string`

Required. The user-defined display name of the Study

### Response body

If successful, the response body contains an instance of `Study`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.studies.list`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
