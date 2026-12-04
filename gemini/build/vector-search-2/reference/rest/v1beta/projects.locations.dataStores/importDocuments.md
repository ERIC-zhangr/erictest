---
title: "Method: projects.locations.dataStores.importDocuments"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.dataStores/importDocuments?hl=zh-cn
---

启动长时间运行的操作，以将文档导入数据存储区。

系统会跳过已成功导入的文件，除非其 Cloud Storage 对象在此之后被覆盖，或者其元数据发生了更改（对于 `SOURCE_FORMAT_DOCUMENT_JSON`）。系统会再次处理之前导入失败的文件。无法导入的个别文件会在错误报告中报告（请参阅 `ImportOutputConfig.error_gcs_prefix`），而不会导致整个导入失败。

`dataStores.importDocuments`、`dataStores.purgeDocuments` 和 `dataStores.patch` 每次针对一个数据存储区运行。当一个操作正在运行时，另一个操作可以等待；在正在运行的操作完成之前，任何进一步的请求都会失败，并显示 `ABORTED`。如需导入多个文件，请在一个请求的 `inputUris` 中列出所有文件，而不是发送并行请求。

### HTTP 请求

`POST https://vectorsearch.googleapis.com/v1beta/{name}:importDocuments`

### 路径参数

| 参数 |  |
| --- | --- |
| `name` | `string` 必需。要将文档导入到的数据存储区的资源名称。格式：`projects/{project}/locations/{location}/dataStores/{dataStore}`。 |

### 请求正文

请求正文中包含结构如下的数据：

| JSON 表示法 |
| --- |
| ``` ImportOutputConfig ``` |

| 字段 |  |
| --- | --- |
| `importOutputConfig` | `object (ImportOutputConfig)` 可选。导入文档输出的目标位置配置：导入的 Error Reporting 报告的写入位置。 |
| 必需。输入的来源。以下是互斥字段的列表。在响应中，最多只能设置其中一个字段： |  |
| `gcsSource` | `object (GcsSource)` 输入内容所在的 Cloud Storage 位置。使用默认的 `sourceFormat` 时，URI 可以是 `gs://my-bucket/folder/*` 等模式，该模式与 `folder` 中的对象直接匹配，但与子文件夹中的对象不匹配。对于 `UNSTRUCTURED` 数据存储区，一次导入最多可包含 10 万个文件；对于 `VIDEO` 数据存储区，一次导入最多可包含 100 个文件。 |
| 互斥字段结束。 |  |

### 响应正文

如果成功，则响应正文包含一个 `Operation` 实例。

### 授权范围

需要以下 OAuth 范围之一：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/vectorsearch`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。

## ImportOutputConfig

导入文档相关输出的目标位置配置。

| JSON 表示法 |
| --- |
| ``` { "errorGcsPrefix": string } ``` |

| 字段 |  |
| --- | --- |
| `errorGcsPrefix` | `string` 可选。Cloud Storage 位置的 URI 前缀，用于写入导入期间遇到的任何错误。前缀不得包含任何对象。错误将作为 JSON 编码的 `google.rpc.Status` 消息，以每行一个的形式，写入此前缀下的分片文件。如果此字段为空，则不会写入错误报告。 |
