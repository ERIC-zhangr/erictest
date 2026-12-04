---
title: "Method: specialistPools.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.specialistPools/create?hl=zh-cn
---

**Full name**: projects.locations.specialistPools.create

Creates a SpecialistPool.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/specialistPools`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The parent Project name for the new SpecialistPool. The form is `projects/{project}/locations/{location}`.

### Request body

The request body contains an instance of `SpecialistPool`.

### Response body

If successful, the response body contains a newly created instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.specialistPools.create`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
