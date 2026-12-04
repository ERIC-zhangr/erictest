---
title: "Method: interactions.getPoll"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/interactions/getPoll?hl=zh-cn
---

**Full name**: interactions.getPoll

Fully typed proto, unary version of interactions.getPoll that returns Interaction proto.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{name}:poll`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the interaction to retrieve. Format: interactions/{interaction}

### Query parameters

`stream`

`boolean`

If true, streams the interaction events as Server-Sent events.

`lastEventId`

`string`

If set, resumes the interaction stream from the chunk after the event marked by the event id. Can only be used if `stream` is true.

`includeInput(deprecated)`

`boolean`

If true, includes the input in the response.

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `Interaction`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.interactions.get`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
