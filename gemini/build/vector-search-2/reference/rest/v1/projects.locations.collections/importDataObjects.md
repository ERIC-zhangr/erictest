---
title: "Method: projects.locations.collections.importDataObjects"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections/importDataObjects?hl=zh-cn
---

启动一项长时间运行的操作，以将 DataObject 导入集合。

### HTTP 请求

`POST https://vectorsearch.googleapis.com/v1/{name}:importDataObjects`

### 路径参数

| 参数 |  |
| --- | --- |
| `name` | `string` 必需。要将 DataObject 导入到的集合的资源名称。格式：`projects/{project}/locations/{location}/collections/{collection}`。 |

### 请求正文

请求正文中包含结构如下的数据：

| JSON 表示法 |
| --- |
| ``` config ``` |

| 字段 |  |
| --- | --- |
| 联合字段 `config`。用于导入数据和错误结果的配置。`config` 只能是下列其中一项： |  |
| `gcsImport` | `object (GcsImportConfig)` 输入内容所在的 Cloud Storage 位置。 |

### 响应正文

如果成功，则响应正文包含一个 `Operation` 实例。

### 授权范围

需要以下 OAuth 范围：

- `https://www.googleapis.com/auth/cloud-platform`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。

### IAM 权限

需要拥有 `name` 资源的以下 [IAM](https://cloud.google.com/iam/docs?hl=zh-cn) 权限：

- `vectorsearch.dataObjects.import`

如需了解详情，请参阅 [IAM 文档](https://cloud.google.com/iam/docs?hl=zh-cn)。

## GcsImportConfig

用于导入的 Google Cloud Storage 配置。

| JSON 表示法 |
| --- |
| ``` { "contentsUri": string, "errorUri": string, "outputUri": string } ``` |

| 字段 |  |
| --- | --- |
| `contentsUri` | `string` 必需。要导入的 Cloud Storage DataObject 的 URI 前缀。 |
| `errorUri` | `string` 必需。用于写入导入期间遇到的任何错误的 Cloud Storage 位置的 URI 前缀。 |
| `outputUri` | `string` 可选。用于写入成功导入的 DataObject 的 DataObject `IDs` 和 `etags` 的 Cloud Storage 位置的 URI 前缀。该服务会将成功导入的 DataObject 写入此前缀下的分片文件。如果此字段为空，则不会写入任何输出。 |
