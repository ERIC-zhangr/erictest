---
title: "Method: featureMonitors.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors/create?hl=zh-cn
---

**Full name**: projects.locations.featureGroups.featureMonitors.create

Creates a new FeatureMonitor in a given project, location and FeatureGroup.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/featureMonitors`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The resource name of FeatureGroup to create FeatureMonitor. Format: `projects/{project}/locations/{location}/featureGroups/{featuregroup}`

### Query parameters

`featureMonitorId`

`string`

Required. The id to use for this FeatureMonitor, which will become the final component of the FeatureGroup's resource name.

This value may be up to 60 characters, and valid characters are `[a-z0-9_]`. The first character cannot be a number.

The value must be unique within the FeatureGroup.

### Request body

The request body contains an instance of `FeatureMonitor`.

### Response body

If successful, the response body contains a newly created instance of `Operation`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.featureMonitors.create`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
