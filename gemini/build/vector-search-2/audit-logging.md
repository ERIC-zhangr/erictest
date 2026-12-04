---
title: "Agent Retrieval 审核日志记录"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/audit-logging?hl=zh-cn
---

借助 Agent Retrieval 的 Cloud Audit Logs，您可以跟踪对资源执行的管理和数据访问操作，从而监控访问和配置更改。您可以在 Logs Explorer 中查询这些日志，并查看哪些 Agent Retrieval API 方法会生成 Cloud Audit Logs。

如需详细了解 Cloud Audit Logs，请参阅以下文档：

- [审核日志类型](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#types)
- [审核日志条目结构](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#audit_log_entry_structure)
- [存储和路由审核日志](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#storing_and_routing_audit_logs)
- [Cloud Logging 价格摘要](https://docs.cloud.google.com/stackdriver/pricing?hl=zh-cn#logs-pricing-summary)
- [启用数据访问审核日志](https://docs.cloud.google.com/logging/docs/audit/configure-data-access?hl=zh-cn)

## 服务名称

如需查看智能体检索审核日志，请执行以下操作：

1. 在 Google Cloud 控制台中，前往 Logs Explorer 页面：

   [转到日志浏览器](https://console.cloud.google.com/logs/query?hl=zh-cn)
2. 将以下查询复制并粘贴到Logs Explorer的**查询**字段中，然后点击**运行查询**。

   ```gdscript
       protoPayload.serviceName="vectorsearch.googleapis.com"

   ```

## 方法（按权限类型）

每个 IAM 权限都有一个 `type` 属性，该属性的值是一个枚举，可以是以下四个值之一：`ADMIN_READ`、`ADMIN_WRITE`、`DATA_READ` 或 `DATA_WRITE`。在您调用某个方法时，Agent Retrieval 会生成一个审核日志，其类别取决于执行该方法所需权限的 `type` 属性。需要 IAM 权限且 `type` 属性值为 `DATA_READ`、`DATA_WRITE` 或 `ADMIN_READ` 的方法会生成[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)审核日志。需要 IAM 权限且 `type` 属性值为 `ADMIN_WRITE` 的方法会生成[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)审核日志。

以下列表中标记为 (LRO) 的 API 方法是长时间运行的操作 (LRO)。
这些方法通常会生成两个审核日志条目：一个在操作开始时生成，另一个在操作结束时生成。如需了解详情，请参阅[长时间运行的操作的审核日志](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)。

| 权限类型 | 方法 |
| --- | --- |
| `ADMIN_READ` | `google.cloud.vectorsearch.v1.VectorSearchService.GetCollection` `google.cloud.vectorsearch.v1.VectorSearchService.GetIndex` `google.cloud.vectorsearch.v1.VectorSearchService.ListCollections` `google.cloud.vectorsearch.v1.VectorSearchService.ListIndexes` `google.cloud.vectorsearch.v1alpha.VectorSearchService.GetCollection` `google.cloud.vectorsearch.v1alpha.VectorSearchService.GetIndex` `google.cloud.vectorsearch.v1alpha.VectorSearchService.ListCollections` `google.cloud.vectorsearch.v1alpha.VectorSearchService.ListIndexes` `google.cloud.vectorsearch.v1beta.VectorSearchService.GetCollection` `google.cloud.vectorsearch.v1beta.VectorSearchService.GetIndex` `google.cloud.vectorsearch.v1beta.VectorSearchService.ListCollections` `google.cloud.vectorsearch.v1beta.VectorSearchService.ListIndexes` `google.longrunning.Operations.GetOperation` `google.longrunning.Operations.ListOperations` |
| `ADMIN_WRITE` | `google.cloud.vectorsearch.v1.VectorSearchService.CreateCollection` (LRO) `google.cloud.vectorsearch.v1.VectorSearchService.CreateIndex` (LRO) `google.cloud.vectorsearch.v1.VectorSearchService.DeleteCollection` (LRO) `google.cloud.vectorsearch.v1.VectorSearchService.DeleteIndex` (LRO) `google.cloud.vectorsearch.v1.VectorSearchService.UpdateCollection` (LRO) `google.cloud.vectorsearch.v1.VectorSearchService.UpdateIndex` (LRO) `google.cloud.vectorsearch.v1alpha.DataStoreService.UpdateDataStore` (LRO) `google.cloud.vectorsearch.v1alpha.VectorSearchService.CreateCollection` (LRO) `google.cloud.vectorsearch.v1alpha.VectorSearchService.CreateIndex` (LRO) `google.cloud.vectorsearch.v1alpha.VectorSearchService.DeleteCollection` (LRO) `google.cloud.vectorsearch.v1alpha.VectorSearchService.DeleteIndex` (LRO) `google.cloud.vectorsearch.v1alpha.VectorSearchService.UpdateCollection` (LRO) `google.cloud.vectorsearch.v1alpha.VectorSearchService.UpdateIndex` (LRO) `google.cloud.vectorsearch.v1beta.DataStoreService.UpdateDataStore` (LRO) `google.cloud.vectorsearch.v1beta.VectorSearchService.CreateCollection` (LRO) `google.cloud.vectorsearch.v1beta.VectorSearchService.CreateIndex` (LRO) `google.cloud.vectorsearch.v1beta.VectorSearchService.DeleteCollection` (LRO) `google.cloud.vectorsearch.v1beta.VectorSearchService.DeleteIndex` (LRO) `google.cloud.vectorsearch.v1beta.VectorSearchService.UpdateCollection` (LRO) `google.cloud.vectorsearch.v1beta.VectorSearchService.UpdateIndex` (LRO) `google.longrunning.Operations.CancelOperation` `google.longrunning.Operations.DeleteOperation` |
| `DATA_READ` | `google.cloud.vectorsearch.v1.DataObjectSearchService.AggregateDataObjects` `google.cloud.vectorsearch.v1.DataObjectSearchService.BatchSearchDataObjects` `google.cloud.vectorsearch.v1.DataObjectSearchService.QueryDataObjects` `google.cloud.vectorsearch.v1.DataObjectSearchService.SearchDataObjects` `google.cloud.vectorsearch.v1.DataObjectService.GetDataObject` `google.cloud.vectorsearch.v1.VectorSearchService.ExportDataObjects` (LRO) `google.cloud.vectorsearch.v1alpha.DataObjectSearchService.AggregateDataObjects` `google.cloud.vectorsearch.v1alpha.DataObjectSearchService.BatchSearchDataObjects` `google.cloud.vectorsearch.v1alpha.DataObjectSearchService.QueryDataObjects` `google.cloud.vectorsearch.v1alpha.DataObjectSearchService.SearchDataObjects` `google.cloud.vectorsearch.v1alpha.DataObjectService.GetDataObject` `google.cloud.vectorsearch.v1alpha.DocumentService.GetDocument` `google.cloud.vectorsearch.v1alpha.DocumentService.ListDocuments` `google.cloud.vectorsearch.v1alpha.VectorSearchService.ExportDataObjects` (LRO) `google.cloud.vectorsearch.v1beta.DataObjectSearchService.AggregateDataObjects` `google.cloud.vectorsearch.v1beta.DataObjectSearchService.BatchSearchDataObjects` `google.cloud.vectorsearch.v1beta.DataObjectSearchService.QueryDataObjects` `google.cloud.vectorsearch.v1beta.DataObjectSearchService.SearchDataObjects` `google.cloud.vectorsearch.v1beta.DataObjectService.GetDataObject` `google.cloud.vectorsearch.v1beta.DocumentService.GetDocument` `google.cloud.vectorsearch.v1beta.DocumentService.ListDocuments` `google.cloud.vectorsearch.v1beta.VectorSearchService.ExportDataObjects` (LRO) |
| `DATA_WRITE` | `google.cloud.vectorsearch.v1.DataObjectService.BatchCreateDataObjects` `google.cloud.vectorsearch.v1.DataObjectService.BatchDeleteDataObjects` `google.cloud.vectorsearch.v1.DataObjectService.BatchUpdateDataObjects` `google.cloud.vectorsearch.v1.DataObjectService.CreateDataObject` `google.cloud.vectorsearch.v1.DataObjectService.DeleteDataObject` `google.cloud.vectorsearch.v1.DataObjectService.UpdateDataObject` `google.cloud.vectorsearch.v1.VectorSearchService.ImportDataObjects` (LRO) `google.cloud.vectorsearch.v1alpha.DataObjectService.BatchCreateDataObjects` `google.cloud.vectorsearch.v1alpha.DataObjectService.BatchDeleteDataObjects` `google.cloud.vectorsearch.v1alpha.DataObjectService.BatchUpdateDataObjects` `google.cloud.vectorsearch.v1alpha.DataObjectService.CreateDataObject` `google.cloud.vectorsearch.v1alpha.DataObjectService.DeleteDataObject` `google.cloud.vectorsearch.v1alpha.DataObjectService.UpdateDataObject` `google.cloud.vectorsearch.v1alpha.VectorSearchService.ImportDataObjects` (LRO) `google.cloud.vectorsearch.v1beta.DataObjectService.BatchCreateDataObjects` `google.cloud.vectorsearch.v1beta.DataObjectService.BatchDeleteDataObjects` `google.cloud.vectorsearch.v1beta.DataObjectService.BatchUpdateDataObjects` `google.cloud.vectorsearch.v1beta.DataObjectService.CreateDataObject` `google.cloud.vectorsearch.v1beta.DataObjectService.DeleteDataObject` `google.cloud.vectorsearch.v1beta.DataObjectService.UpdateDataObject` `google.cloud.vectorsearch.v1beta.VectorSearchService.ImportDataObjects` (LRO) |

## API 接口审核日志

如需了解如何评估每种方法的权限以及评估哪些权限，请参阅 Agent Retrieval 的 Identity and Access Management 文档。

### `google.cloud.vectorsearch.v1.DataObjectSearchService`

以下审核日志与属于 `google.cloud.vectorsearch.v1.DataObjectSearchService` 的方法相关联。

#### `AggregateDataObjects`

- **方法**：`google.cloud.vectorsearch.v1.DataObjectSearchService.AggregateDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.query - DATA_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectSearchService.AggregateDataObjects"`

#### `BatchSearchDataObjects`

- **方法**：`google.cloud.vectorsearch.v1.DataObjectSearchService.BatchSearchDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.search - DATA_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectSearchService.BatchSearchDataObjects"`

#### `QueryDataObjects`

- **方法**：`google.cloud.vectorsearch.v1.DataObjectSearchService.QueryDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.query - DATA_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectSearchService.QueryDataObjects"`

#### `SearchDataObjects`

- **方法**：`google.cloud.vectorsearch.v1.DataObjectSearchService.SearchDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.search - DATA_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectSearchService.SearchDataObjects"`

### `google.cloud.vectorsearch.v1.DataObjectService`

以下审核日志与属于 `google.cloud.vectorsearch.v1.DataObjectService` 的方法相关联。

#### `BatchCreateDataObjects`

- **方法**：`google.cloud.vectorsearch.v1.DataObjectService.BatchCreateDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.create - DATA_WRITE`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectService.BatchCreateDataObjects"`

#### `BatchDeleteDataObjects`

- **方法**：`google.cloud.vectorsearch.v1.DataObjectService.BatchDeleteDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.delete - DATA_WRITE`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectService.BatchDeleteDataObjects"`

#### `BatchUpdateDataObjects`

- **方法**：`google.cloud.vectorsearch.v1.DataObjectService.BatchUpdateDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.update - DATA_WRITE`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectService.BatchUpdateDataObjects"`

#### `CreateDataObject`

- **方法**：`google.cloud.vectorsearch.v1.DataObjectService.CreateDataObject`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.create - DATA_WRITE`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectService.CreateDataObject"`

#### `DeleteDataObject`

- **方法**：`google.cloud.vectorsearch.v1.DataObjectService.DeleteDataObject`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.delete - DATA_WRITE`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectService.DeleteDataObject"`

#### `GetDataObject`

- **方法**：`google.cloud.vectorsearch.v1.DataObjectService.GetDataObject`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.get - DATA_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectService.GetDataObject"`

#### `UpdateDataObject`

- **方法**：`google.cloud.vectorsearch.v1.DataObjectService.UpdateDataObject`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.update - DATA_WRITE`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectService.UpdateDataObject"`

### `google.cloud.vectorsearch.v1.VectorSearchService`

以下审核日志与属于 `google.cloud.vectorsearch.v1.VectorSearchService` 的方法相关联。

#### `CreateCollection`

- **方法**：`google.cloud.vectorsearch.v1.VectorSearchService.CreateCollection`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `vectorsearch.collections.create - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.CreateCollection"`

#### `CreateIndex`

- **方法**：`google.cloud.vectorsearch.v1.VectorSearchService.CreateIndex`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `vectorsearch.indexes.create - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.CreateIndex"`

#### `DeleteCollection`

- **方法**：`google.cloud.vectorsearch.v1.VectorSearchService.DeleteCollection`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `vectorsearch.indexes.delete - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.DeleteCollection"`

#### `DeleteIndex`

- **方法**：`google.cloud.vectorsearch.v1.VectorSearchService.DeleteIndex`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `vectorsearch.indexes.delete - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.DeleteIndex"`

#### `ExportDataObjects`

- **方法**：`google.cloud.vectorsearch.v1.VectorSearchService.ExportDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.export - DATA_READ`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.ExportDataObjects"`

#### `GetCollection`

- **方法**：`google.cloud.vectorsearch.v1.VectorSearchService.GetCollection`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.collections.get - ADMIN_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.GetCollection"`

#### `GetIndex`

- **方法**：`google.cloud.vectorsearch.v1.VectorSearchService.GetIndex`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.indexes.get - ADMIN_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.GetIndex"`

#### `ImportDataObjects`

- **方法**：`google.cloud.vectorsearch.v1.VectorSearchService.ImportDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.import - DATA_WRITE`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.ImportDataObjects"`

#### `ListCollections`

- **方法**：`google.cloud.vectorsearch.v1.VectorSearchService.ListCollections`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.collections.list - ADMIN_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.ListCollections"`

#### `ListIndexes`

- **方法**：`google.cloud.vectorsearch.v1.VectorSearchService.ListIndexes`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.indexes.list - ADMIN_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.ListIndexes"`

#### `UpdateCollection`

- **方法**：`google.cloud.vectorsearch.v1.VectorSearchService.UpdateCollection`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `vectorsearch.collections.update - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.UpdateCollection"`

#### `UpdateIndex`

- **方法**：`google.cloud.vectorsearch.v1.VectorSearchService.UpdateIndex`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `vectorsearch.indexes.update - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.UpdateIndex"`

### `google.cloud.vectorsearch.v1alpha.DataObjectSearchService`

以下审核日志与属于 `google.cloud.vectorsearch.v1alpha.DataObjectSearchService` 的方法相关联。

#### `AggregateDataObjects`

- **方法**：`google.cloud.vectorsearch.v1alpha.DataObjectSearchService.AggregateDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.query - DATA_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectSearchService.AggregateDataObjects"`

#### `BatchSearchDataObjects`

- **方法**：`google.cloud.vectorsearch.v1alpha.DataObjectSearchService.BatchSearchDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.search - DATA_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectSearchService.BatchSearchDataObjects"`

#### `QueryDataObjects`

- **方法**：`google.cloud.vectorsearch.v1alpha.DataObjectSearchService.QueryDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.query - DATA_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectSearchService.QueryDataObjects"`

#### `SearchDataObjects`

- **方法**：`google.cloud.vectorsearch.v1alpha.DataObjectSearchService.SearchDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.search - DATA_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectSearchService.SearchDataObjects"`

### `google.cloud.vectorsearch.v1alpha.DataObjectService`

以下审核日志与属于 `google.cloud.vectorsearch.v1alpha.DataObjectService` 的方法相关联。

#### `BatchCreateDataObjects`

- **方法**：`google.cloud.vectorsearch.v1alpha.DataObjectService.BatchCreateDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.create - DATA_WRITE`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectService.BatchCreateDataObjects"`

#### `BatchDeleteDataObjects`

- **方法**：`google.cloud.vectorsearch.v1alpha.DataObjectService.BatchDeleteDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.delete - DATA_WRITE`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectService.BatchDeleteDataObjects"`

#### `BatchUpdateDataObjects`

- **方法**：`google.cloud.vectorsearch.v1alpha.DataObjectService.BatchUpdateDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.update - DATA_WRITE`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectService.BatchUpdateDataObjects"`

#### `CreateDataObject`

- **方法**：`google.cloud.vectorsearch.v1alpha.DataObjectService.CreateDataObject`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.create - DATA_WRITE`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectService.CreateDataObject"`

#### `DeleteDataObject`

- **方法**：`google.cloud.vectorsearch.v1alpha.DataObjectService.DeleteDataObject`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.delete - DATA_WRITE`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectService.DeleteDataObject"`

#### `GetDataObject`

- **方法**：`google.cloud.vectorsearch.v1alpha.DataObjectService.GetDataObject`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.get - DATA_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectService.GetDataObject"`

#### `UpdateDataObject`

- **方法**：`google.cloud.vectorsearch.v1alpha.DataObjectService.UpdateDataObject`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.update - DATA_WRITE`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectService.UpdateDataObject"`

### `google.cloud.vectorsearch.v1alpha.DataStoreService`

以下审核日志与属于 `google.cloud.vectorsearch.v1alpha.DataStoreService` 的方法相关联。

#### `UpdateDataStore`

- **方法**：`google.cloud.vectorsearch.v1alpha.DataStoreService.UpdateDataStore`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `vectorsearch.dataStores.update - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataStoreService.UpdateDataStore"`

### `google.cloud.vectorsearch.v1alpha.DocumentService`

以下审核日志与属于 `google.cloud.vectorsearch.v1alpha.DocumentService` 的方法相关联。

#### `GetDocument`

- **方法**：`google.cloud.vectorsearch.v1alpha.DocumentService.GetDocument`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.documents.get - DATA_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DocumentService.GetDocument"`

#### `ListDocuments`

- **方法**：`google.cloud.vectorsearch.v1alpha.DocumentService.ListDocuments`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.documents.list - DATA_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DocumentService.ListDocuments"`

### `google.cloud.vectorsearch.v1alpha.VectorSearchService`

以下审核日志与属于 `google.cloud.vectorsearch.v1alpha.VectorSearchService` 的方法相关联。

#### `CreateCollection`

- **方法**：`google.cloud.vectorsearch.v1alpha.VectorSearchService.CreateCollection`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `vectorsearch.collections.create - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.CreateCollection"`

#### `CreateIndex`

- **方法**：`google.cloud.vectorsearch.v1alpha.VectorSearchService.CreateIndex`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `vectorsearch.indexes.create - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.CreateIndex"`

#### `DeleteCollection`

- **方法**：`google.cloud.vectorsearch.v1alpha.VectorSearchService.DeleteCollection`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `vectorsearch.indexes.delete - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.DeleteCollection"`

#### `DeleteIndex`

- **方法**：`google.cloud.vectorsearch.v1alpha.VectorSearchService.DeleteIndex`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `vectorsearch.indexes.delete - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.DeleteIndex"`

#### `ExportDataObjects`

- **方法**：`google.cloud.vectorsearch.v1alpha.VectorSearchService.ExportDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.export - DATA_READ`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.ExportDataObjects"`

#### `GetCollection`

- **方法**：`google.cloud.vectorsearch.v1alpha.VectorSearchService.GetCollection`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.collections.get - ADMIN_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.GetCollection"`

#### `GetIndex`

- **方法**：`google.cloud.vectorsearch.v1alpha.VectorSearchService.GetIndex`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.indexes.get - ADMIN_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.GetIndex"`

#### `ImportDataObjects`

- **方法**：`google.cloud.vectorsearch.v1alpha.VectorSearchService.ImportDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.import - DATA_WRITE`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.ImportDataObjects"`

#### `ListCollections`

- **方法**：`google.cloud.vectorsearch.v1alpha.VectorSearchService.ListCollections`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.collections.list - ADMIN_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.ListCollections"`

#### `ListIndexes`

- **方法**：`google.cloud.vectorsearch.v1alpha.VectorSearchService.ListIndexes`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.indexes.list - ADMIN_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.ListIndexes"`

#### `UpdateCollection`

- **方法**：`google.cloud.vectorsearch.v1alpha.VectorSearchService.UpdateCollection`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `vectorsearch.collections.update - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.UpdateCollection"`

#### `UpdateIndex`

- **方法**：`google.cloud.vectorsearch.v1alpha.VectorSearchService.UpdateIndex`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `vectorsearch.indexes.update - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.UpdateIndex"`

### `google.cloud.vectorsearch.v1beta.DataObjectSearchService`

以下审核日志与属于 `google.cloud.vectorsearch.v1beta.DataObjectSearchService` 的方法相关联。

#### `AggregateDataObjects`

- **方法**：`google.cloud.vectorsearch.v1beta.DataObjectSearchService.AggregateDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.query - DATA_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectSearchService.AggregateDataObjects"`

#### `BatchSearchDataObjects`

- **方法**：`google.cloud.vectorsearch.v1beta.DataObjectSearchService.BatchSearchDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.search - DATA_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectSearchService.BatchSearchDataObjects"`

#### `QueryDataObjects`

- **方法**：`google.cloud.vectorsearch.v1beta.DataObjectSearchService.QueryDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.query - DATA_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectSearchService.QueryDataObjects"`

#### `SearchDataObjects`

- **方法**：`google.cloud.vectorsearch.v1beta.DataObjectSearchService.SearchDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.search - DATA_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectSearchService.SearchDataObjects"`

### `google.cloud.vectorsearch.v1beta.DataObjectService`

以下审核日志与属于 `google.cloud.vectorsearch.v1beta.DataObjectService` 的方法相关联。

#### `BatchCreateDataObjects`

- **方法**：`google.cloud.vectorsearch.v1beta.DataObjectService.BatchCreateDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.create - DATA_WRITE`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectService.BatchCreateDataObjects"`

#### `BatchDeleteDataObjects`

- **方法**：`google.cloud.vectorsearch.v1beta.DataObjectService.BatchDeleteDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.delete - DATA_WRITE`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectService.BatchDeleteDataObjects"`

#### `BatchUpdateDataObjects`

- **方法**：`google.cloud.vectorsearch.v1beta.DataObjectService.BatchUpdateDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.update - DATA_WRITE`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectService.BatchUpdateDataObjects"`

#### `CreateDataObject`

- **方法**：`google.cloud.vectorsearch.v1beta.DataObjectService.CreateDataObject`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.create - DATA_WRITE`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectService.CreateDataObject"`

#### `DeleteDataObject`

- **方法**：`google.cloud.vectorsearch.v1beta.DataObjectService.DeleteDataObject`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.delete - DATA_WRITE`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectService.DeleteDataObject"`

#### `GetDataObject`

- **方法**：`google.cloud.vectorsearch.v1beta.DataObjectService.GetDataObject`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.get - DATA_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectService.GetDataObject"`

#### `UpdateDataObject`

- **方法**：`google.cloud.vectorsearch.v1beta.DataObjectService.UpdateDataObject`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.update - DATA_WRITE`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectService.UpdateDataObject"`

### `google.cloud.vectorsearch.v1beta.DataStoreService`

以下审核日志与属于 `google.cloud.vectorsearch.v1beta.DataStoreService` 的方法相关联。

#### `UpdateDataStore`

- **方法**：`google.cloud.vectorsearch.v1beta.DataStoreService.UpdateDataStore`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `vectorsearch.dataStores.update - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataStoreService.UpdateDataStore"`

### `google.cloud.vectorsearch.v1beta.DocumentService`

以下审核日志与属于 `google.cloud.vectorsearch.v1beta.DocumentService` 的方法相关联。

#### `GetDocument`

- **方法**：`google.cloud.vectorsearch.v1beta.DocumentService.GetDocument`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.documents.get - DATA_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.DocumentService.GetDocument"`

#### `ListDocuments`

- **方法**：`google.cloud.vectorsearch.v1beta.DocumentService.ListDocuments`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.documents.list - DATA_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.DocumentService.ListDocuments"`

### `google.cloud.vectorsearch.v1beta.VectorSearchService`

以下审核日志与属于 `google.cloud.vectorsearch.v1beta.VectorSearchService` 的方法相关联。

#### `CreateCollection`

- **方法**：`google.cloud.vectorsearch.v1beta.VectorSearchService.CreateCollection`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `vectorsearch.collections.create - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.CreateCollection"`

#### `CreateIndex`

- **方法**：`google.cloud.vectorsearch.v1beta.VectorSearchService.CreateIndex`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `vectorsearch.indexes.create - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.CreateIndex"`

#### `DeleteCollection`

- **方法**：`google.cloud.vectorsearch.v1beta.VectorSearchService.DeleteCollection`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `vectorsearch.indexes.delete - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.DeleteCollection"`

#### `DeleteIndex`

- **方法**：`google.cloud.vectorsearch.v1beta.VectorSearchService.DeleteIndex`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `vectorsearch.indexes.delete - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.DeleteIndex"`

#### `ExportDataObjects`

- **方法**：`google.cloud.vectorsearch.v1beta.VectorSearchService.ExportDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.export - DATA_READ`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.ExportDataObjects"`

#### `GetCollection`

- **方法**：`google.cloud.vectorsearch.v1beta.VectorSearchService.GetCollection`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.collections.get - ADMIN_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.GetCollection"`

#### `GetIndex`

- **方法**：`google.cloud.vectorsearch.v1beta.VectorSearchService.GetIndex`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.indexes.get - ADMIN_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.GetIndex"`

#### `ImportDataObjects`

- **方法**：`google.cloud.vectorsearch.v1beta.VectorSearchService.ImportDataObjects`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.dataObjects.import - DATA_WRITE`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.ImportDataObjects"`

#### `ListCollections`

- **方法**：`google.cloud.vectorsearch.v1beta.VectorSearchService.ListCollections`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.collections.list - ADMIN_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.ListCollections"`

#### `ListIndexes`

- **方法**：`google.cloud.vectorsearch.v1beta.VectorSearchService.ListIndexes`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.indexes.list - ADMIN_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.ListIndexes"`

#### `UpdateCollection`

- **方法**：`google.cloud.vectorsearch.v1beta.VectorSearchService.UpdateCollection`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `vectorsearch.collections.update - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.UpdateCollection"`

#### `UpdateIndex`

- **方法**：`google.cloud.vectorsearch.v1beta.VectorSearchService.UpdateIndex`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `vectorsearch.indexes.update - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.UpdateIndex"`

### `google.longrunning.Operations`

以下审核日志与属于 `google.longrunning.Operations` 的方法相关联。

#### `CancelOperation`

- **方法**：`google.longrunning.Operations.CancelOperation`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `vectorsearch.operations.cancel - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.longrunning.Operations.CancelOperation"`

#### `DeleteOperation`

- **方法**：`google.longrunning.Operations.DeleteOperation`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `vectorsearch.operations.delete - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.longrunning.Operations.DeleteOperation"`

#### `GetOperation`

- **方法**：`google.longrunning.Operations.GetOperation`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.operations.get - ADMIN_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.longrunning.Operations.GetOperation"`

#### `ListOperations`

- **方法**：`google.longrunning.Operations.ListOperations`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `vectorsearch.operations.list - ADMIN_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.longrunning.Operations.ListOperations"`

## 不会生成审核日志的方法

由于以下一个或多个原因，方法可能不会生成审核日志：

- 这是一种会产生大量日志的方法，日志生成和存储的费用高昂。
- 它的审核价值较低。
- 其他审核或平台日志已提供方法覆盖功能。

以下方法不会生成审核日志：

- `google.cloud.location.Locations.GetLocation`
- `google.cloud.location.Locations.ListLocations`
- `google.longrunning.Operations.WaitOperation`
