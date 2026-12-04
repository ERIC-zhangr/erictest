---
title: "Method: modelDeploymentMonitoringJobs.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs/create?hl=zh-cn
---

**Full name**: projects.locations.modelDeploymentMonitoringJobs.create

Creates a ModelDeploymentMonitoringJob. It will run periodically on a configured interval.

### Endpoint

                post

`https://{service-endpoint}/v1beta1/{parent}/modelDeploymentMonitoringJobs`

Where `{service-endpoint}` is one of the [supported service endpoints](../../../rest.md#rest_endpoints).

### Path parameters

`parent`

`string`

Required. The parent of the ModelDeploymentMonitoringJob. Format: `projects/{project}/locations/{location}`

### Request body

The request body contains an instance of `ModelDeploymentMonitoringJob`.

### Response body

If successful, the response body contains a newly created instance of `ModelDeploymentMonitoringJob`.

### IAM Permissions

Requires the following [IAM](https://cloud.google.com/iam/docs) permission on the `parent` resource:

- `aiplatform.modelDeploymentMonitoringJobs.create`

For more information, see the [IAM documentation](https://cloud.google.com/iam/docs).
