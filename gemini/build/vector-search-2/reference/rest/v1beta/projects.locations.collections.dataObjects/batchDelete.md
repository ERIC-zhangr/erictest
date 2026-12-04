---
title: "Method: projects.locations.collections.dataObjects.batchDelete"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchDelete?hl=zh-cn
---

批量删除 dataObject。

### HTTP 请求

`POST https://vectorsearch.googleapis.com/v1beta/{parent}/dataObjects:batchDelete`

### 路径参数

| 参数 |  |
| --- | --- |
| `parent` | `string` 必需。要删除 DataObject 的 Collection 的资源名称。格式：`projects/{project}/locations/{location}/collections/{collection}`。 |

### 请求正文

请求正文中包含结构如下的数据：

| JSON 表示法 |
| --- |
| ``` DeleteDataObjectRequest ``` |

| 字段 |  |
| --- | --- |
| `requests[]` | `object (DeleteDataObjectRequest)` 必需。指定要删除的资源的请求消息。一个批次最多可以删除 1000 个 DataObject。 |

### 响应正文

如果成功，则响应正文为空的 JSON 对象。

### 授权范围

需要以下 OAuth 范围：

- `https://www.googleapis.com/auth/cloud-platform`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。

### IAM 权限

需要拥有 `parent` 资源的以下 [IAM](https://cloud.google.com/iam/docs?hl=zh-cn) 权限：

- `vectorsearch.dataObjects.delete`

如需了解详情，请参阅 [IAM 文档](https://cloud.google.com/iam/docs?hl=zh-cn)。

## DeleteDataObjectRequest

`DataObjectService.DeleteDataObject` 的请求消息。

| JSON 表示法 |
| --- |
| ``` { "name": string, "etag": string } ``` |

| 字段 |  |
| --- | --- |
| `name` | `string` 必需。要删除的 DataObject 资源的名称。格式：`projects/{project}/locations/{location}/collections/{collection}/dataObjects/{dataObject}` |
| `etag` | `string` 可选。DataObject 的当前 ETag。如果提供的 etag 与 DataObject 的当前 etag 不匹配，删除操作将被阻止并返回 ABORTED 错误。 |
