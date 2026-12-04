---
title: "Method: reasoningEngines.asyncQuery"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/asyncQuery?hl=zh-cn
---

**Full name**: projects.locations.reasoningEngines.asyncQuery

Async query using a reasoning engine.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{name}:asyncQuery`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the ReasoningEngine resource to use. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### Request body

The request body contains data with the following structure:

Fields

`inputGcsUri`

`string`

Optional. Input Cloud Storage URI for the Async query. If you are not bringing your own container (BYOC), the content of the file should be a JSON object with an `input` field matching the `input` field of `QueryReasoningEngineRequest` (e.g. `{ "input": { "userId": "hello", "message":"$QUERY"} }`). For BYOC, the content of the file depends on the the agent application.

`outputGcsUri`

`string`

Optional. Output Cloud Storage URI for the Async query. This contains the final response of the query.

### Response body

If successful, the response body contains an instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.reasoningEngines.query`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
