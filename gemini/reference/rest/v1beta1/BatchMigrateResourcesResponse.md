---
title: "BatchMigrateResourcesResponse"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BatchMigrateResourcesResponse?hl=zh-cn
---

Response message for `MigrationService.BatchMigrateResources`.

Fields

`migrateResourceResponses[]`

`object (MigrateResourceResponse)`

Successfully migrated resources.

| JSON representation |
| --- |
| ``` MigrateResourceResponse ``` |

## MigrateResourceResponse

Describes a successfully migrated resource.

Fields

`migratableResource`

`object (MigratableResource)`

Before migration, the identifier in ml.googleapis.com, automl.googleapis.com or datalabeling.googleapis.com.

`migrated_resource`

`Union type`

After migration, the resource name in Agent Platform. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`dataset`

`string`

Migrated Dataset's resource name.

`model`

`string`

Migrated Model's resource name.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` MigratableResource ``` |
