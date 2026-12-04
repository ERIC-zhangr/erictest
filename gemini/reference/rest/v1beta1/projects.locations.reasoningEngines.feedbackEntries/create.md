---
title: "Method: feedbackEntries.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.feedbackEntries/create?hl=zh-cn
---

**Full name**: projects.locations.reasoningEngines.feedbackEntries.create

Creates a new FeedbackEntry.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/feedbackEntries`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of the ReasoningEngine in which to create the FeedbackEntry.

Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`

### Request body

The request body contains an instance of `FeedbackEntry`.

### Response body

If successful, the response body contains a newly created instance of `Operation`.
