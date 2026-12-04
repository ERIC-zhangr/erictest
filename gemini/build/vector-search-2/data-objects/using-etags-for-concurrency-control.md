---
title: "使用 ETag 进行数据对象并发控制"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/using-etags-for-concurrency-control?hl=zh-cn
---

智能体检索（以前称为 Vector Search 2.0）支持使用 ETag（实体标记）进行**乐观并发控制 (OCC)**，ETag 是表示特定[数据对象](data-objects.md)版本的不透明标识符。

当多个进程（例如实时 API 更新和批量导入作业）同时对同一数据集进行操作时，它们可能会覆盖彼此的更改（*最后一次写入的内容会生效*）。ETag 可让您保证数据完整性，并确保自您上次读取记录以来，其他进程未修改该记录。

## ETag 的运作方式

1. **读取**：当您[创建](data-objects.md#creating_a_data_object)或[获取](data-objects.md#get_a_data_object)数据对象时，服务器会返回一个 ETag 字符串，表示数据对象的确切版本。
2. **修改**：您在本地对数据对象进行更改。
3. **写入**：您将 [update](data-objects.md#updating_a_data_object) 或 [delete](data-objects.md#delete_data_objects) 请求发送回智能体检索，其中包含您最初收到的 ETag。
4. **验证**：服务器会检查提供的 ETag 是否与数据库中存储的当前 ETag 匹配。

  - 如果**匹配**，则操作成功，服务器会为更新后的数据对象返回一个新的 ETag。
  - 如果**不匹配**，则操作会被阻止，并且服务器会返回 `ABORTED` 错误（HTTP **409 冲突**）。

> **注意**： 如果您的请求省略了 ETag，Agent Retrieval 会覆盖现有数据，而不会检查是否存在冲突。

## 检索 ETag

您必须先从系统中检索最新版本，然后才能使用 ETag 进行并发控制。

您可以通过以下方式检索 ETag：

- **实时 API 响应**：当您对 `DataObjectService` 调用读取或写入方法（例如 `GetDataObject`、`ListDataObjects`、`CreateDataObject` 或 `UpdateDataObject`）时，返回的数据对象资源会包含其当前 ETag。
- **导入 API 输出**：调用 `ImportDataObjects` 时，您可以在 `GcsImportConfig` 字段 `output-uri` 中指定 Cloud Storage 的 URI 前缀。如果导入作业成功，系统会创建 [JSONL](https://jsonlines.org/) 文件，其中每行都包含导入的数据对象的 ID 和 ETag。其格式如下：

  `{ "id": "movie-789", "etag": "a3b8c1d9-e4f2-4a1b-9c8d-0e6f7a8b9c0d"}`

  > **注意** ：导入作业期间遇到的任何错误都会写入到必填字段 `error_uri` 中指定的 URI 前缀处的文件中。
- **Export API (`ExportDataObjects`)** - 将数据从智能体检索导出到 Cloud Storage 时，生成的规范 JSONL 数据文件会包含所有导出数据对象的 ETag。

## 创建数据对象

调用 `CreateDataObject` 或 `BatchCreateDataObjects` 时，您在请求中提供的任何 ETag 都会被忽略，因为数据对象尚不存在。

如果创建请求成功，服务器会在返回的数据对象资源中包含新生成的 ETag。

## 更新数据对象

如需使用 `UpdateDataObject` 或 `BatchUpdateDataObjects` 安全地更新现有记录，请在请求中直接将 ETag 包含在数据对象资源中。

```json
{
  "name": "projects/my-project/locations/us-central1/collections/my-collection/dataObjects/movie-789",
  "etag": "a3b8c1d9-e4f2-4a1b-9c8d-0e6f7a8b9c0d",
  "data": {
    "genre": ["science-fiction", "thriller", "action"]
  }
}
```

## 删除数据对象

由于 `DeleteDataObject` 和 `BatchDeleteDataObjects` 方法不接受完整的数据对象资源作为其载荷，因此必须在 `DeleteDataObjectRequest` 中将 ETag 作为顶级字段提供。

```json
{
  "name": "projects/my-project/locations/us-central1/collections/my-collection/dataObjects/movie-789",
  "etag": "a3b8c1d9-e4f2-4a1b-9c8d-0e6f7a8b9c0d"
}
```

## 将 ETag 与批量提取 (`ImportDataObjects`) 搭配使用

使用 `ImportDataObjects` API 会异步运行，并且可能会与实时更新发生冲突。在 [JSONL](../../../index.md#jsonl) 导入文件中添加 `etag` 字段，以便在导入期间强制执行并发控制。

Gemini Enterprise Agent Platform 上的 Vector Search 会自动检测每条记录的冲突解决模式：

- **使用 ETag (OCC)**：如果提供了 ETag，但与服务器的当前版本不匹配，则特定记录将无法导入。然后，系统会将失败记录到您指定的错误 URI，但导入作业的其余部分会继续。
- **不含 ETag**：如果省略 ETag，系统会提取记录，并覆盖所有现有数据。这样可以在不需要并发控制时最大限度地提高吞吐量。

### JSONL 格式

在导入文件的 JSON 对象的根级别添加 ETag，如以下示例所示。

```json
{ "id": "movie-789", "etag": "a3b8c1d9-e4f2-4a1b-9c8d-0e6f7a8b9c0d", "data":{ "genre": ["science-fiction", "thriller"] }, "vectors": { ... } }
```

> **重要提示**： 只有在使用**规范 Agent Retrieval JSONL 格式**时，才支持 ETag。旧版 Vector Search 1.0 输入格式不支持 `etag` 字段。

## 处理并发错误

如果操作未能通过 ETag 检查，API 将返回 `ABORTED` (HTTP **409 Conflict**) 错误代码。

**建议的错误处理方式**：

当您收到 `ABORTED` 错误时，您的应用应：

1. 从服务器重新提取最新版本的数据对象。
2. 解决新提取的数据与预期更新之间的任何业务逻辑冲突。
3. 使用新的 ETag 重试该操作。

## 接下来怎么做？

- 了解[集合索引](../indexes/indexes.md)。
- 了解如何[查询](../query-search/query.md)和[搜索](../query-search/search.md)数据对象。
