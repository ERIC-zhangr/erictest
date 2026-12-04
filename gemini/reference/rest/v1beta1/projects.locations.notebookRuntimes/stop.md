---
title: "Method: notebookRuntimes.stop"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimes/stop?hl=zh-cn
---

**Full name**: projects.locations.notebookRuntimes.stop

Stops a NotebookRuntime.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{name}:stop`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the NotebookRuntime resource to be stopped. Instead of checking whether the name is in valid NotebookRuntime resource name format, directly throw NotFound exception if there is no such NotebookRuntime in spanner.

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `Operation`.
