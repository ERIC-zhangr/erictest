---
title: "BatchMigrateResourcesOperationMetadata"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BatchMigrateResourcesOperationMetadata?hl=zh-cn
---

Runtime operation information for `MigrationService.BatchMigrateResources`.

Fields

`genericMetadata`

`object (GenericOperationMetadata)`

The common part of the operation metadata.

`partialResults[]`

`object (PartialResult)`

Partial results that reflect the latest migration operation progress.

| JSON representation |
| --- |
| ``` GenericOperationMetadata ``` |

## PartialResult

Represents a partial result in batch migration operation for one `MigrateResourceRequest`.

Fields

`request`

`object (MigrateResourceRequest)`

It's the same as the value in `BatchMigrateResourcesRequest.migrate_resource_requests`.

`result`

`Union type`

If the resource's migration is ongoing, none of the result will be set. If the resource's migration is finished, either error or one of the migrated resource name will be filled. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`error`

`object (Status)`

The error result of the migration request in case of failure.

`model`

`string`

Migrated model resource name.

`dataset`

`string`

Migrated dataset resource name.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` MigrateResourceRequest ``` |
