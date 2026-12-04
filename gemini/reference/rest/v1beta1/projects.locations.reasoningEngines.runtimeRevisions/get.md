---
title: "Method: runtimeRevisions.get"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.runtimeRevisions/get?hl=zh-cn
---

**Full name**: projects.locations.reasoningEngines.runtimeRevisions.get

Gets a reasoning engine runtime revision.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the ReasoningEngineRuntimeRevision resource. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/runtimeRevisions/{runtimeRevision}`

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `ReasoningEngineRuntimeRevision`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.reasoningEngineRuntimeRevisions.get`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
