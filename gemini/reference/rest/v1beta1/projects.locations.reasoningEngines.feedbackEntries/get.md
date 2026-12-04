---
title: "Method: feedbackEntries.get"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.feedbackEntries/get?hl=zh-cn
---

**Full name**: projects.locations.reasoningEngines.feedbackEntries.get

Retrieves a single FeedbackEntry by its resource name.

### Endpoint

                get

`https://{service-endpoint}/v1beta1/{name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The resource name of the FeedbackEntry to retrieve.

Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/feedbackEntries/{feedbackEntry}`

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `FeedbackEntry`.
