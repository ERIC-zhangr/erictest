---
title: "Method: reasoningEngines.patch"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/patch?hl=zh-cn
---

**Full name**: projects.locations.reasoningEngines.patch

Updates a reasoning engine.

### Endpoint

                patch

`https://{service-endpoint}/v1beta1/{reasoningEngine.name}`

`PATCH https://{service-endpoint}/v1beta1/{reasoningEngine.name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`reasoningEngine.name`

`string`

Identifier. The resource name of the ReasoningEngine. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### Query parameters

`updateMask`

`string (FieldMask format)`

Optional. Mask specifying which fields to update.

This is a comma-separated list of fully qualified names of fields. Example: `"user.displayName,photo"`.

### Request body

The request body contains an instance of `ReasoningEngine`.

### Response body

If successful, the response body contains an instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.reasoningEngines.update`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
