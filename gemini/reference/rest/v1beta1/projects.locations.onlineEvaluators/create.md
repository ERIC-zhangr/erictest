---
title: "Method: onlineEvaluators.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators/create?hl=zh-cn
---

**Full name**: projects.locations.onlineEvaluators.create

Creates an OnlineEvaluator in the given project and location.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/onlineEvaluators`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The parent resource where the OnlineEvaluator will be created. Format: projects/{project}/locations/{location}.

### Request body

The request body contains an instance of `OnlineEvaluator`.

### Response body

If successful, the response body contains a newly created instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.onlineEvaluators.create`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
