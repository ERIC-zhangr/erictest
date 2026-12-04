---
title: "Method: runtimeRevisions.streamQuery"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.runtimeRevisions/streamQuery?hl=zh-cn
---

**Full name**: projects.locations.reasoningEngines.runtimeRevisions.streamQuery

Streams queries using a reasoning engine.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{name}:streamQuery`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the ReasoningEngine resource to use. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### Request body

The request body contains data with the following structure:

Fields

`input`

`object (Struct format)`

Optional. Input content provided by users in JSON object format. Examples include text query, function calling parameters, media bytes, etc.

`classMethod`

`string`

Optional. Class method to be used for the stream query. It is optional and defaults to "stream_query" if unspecified.

### Response body

If successful, the response is a generic HTTP response whose format is defined by the method.

### IAM Permissions

Requires **one of** the following [IAM](https://cloud.google.com/iam/docs) permissions on the `name` resource, depending on the resource type:

- `aiplatform.reasoningEngines.query`
- `aiplatform.reasoningEngineRuntimeRevisions.query`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
