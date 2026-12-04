---
title: "Method: features.get"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.entityTypes.features/get?hl=zh-cn
---

**Full name**: projects.locations.featurestores.entityTypes.features.get

Gets details of a single feature.

### Endpoint

                get

`https://{service-endpoint}/v1/{name}`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`name`

`string`

Required. The name of the feature resource. Format for entityType as parent: `projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}` Format for featureGroup as parent: `projects/{project}/locations/{location}/featureGroups/{featureGroup}`

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `Feature`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `name` resource:

- `aiplatform.features.get`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
