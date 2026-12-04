---
title: "Method: notebookRuntimes.start"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimes/start?hl=zh-cn
---

**Full name**: projects.locations.notebookRuntimes.start

Starts a NotebookRuntime.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{name}:start`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the NotebookRuntime resource to be started. Instead of checking whether the name is in valid NotebookRuntime resource name format, directly throw NotFound exception if there is no such NotebookRuntime in spanner.

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.notebookRuntimes.start`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
