---
title: "Method: projects.locations.collections.dataObjects.delete"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/delete?hl=zh-cn
---

删除 dataObject。

### HTTP 请求

`DELETE https://vectorsearch.googleapis.com/v1beta/{name}`

### 路径参数

| 参数 |  |
| --- | --- |
| `name` | `string` 必需。要删除的 DataObject 资源的名称。格式：`projects/{project}/locations/{location}/collections/{collection}/dataObjects/{dataObject}` |

### 查询参数

| 参数 |  |
| --- | --- |
| `etag` | `string` 可选。DataObject 的当前 etag。如果提供的 etag 与 DataObject 的当前 etag 不匹配，删除操作将被阻止并返回 ABORTED 错误。 |

### 请求正文

请求正文必须为空。

### 响应正文

如果成功，则响应正文为空的 JSON 对象。

### 授权范围

需要以下 OAuth 范围：

- `https://www.googleapis.com/auth/cloud-platform`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。

### IAM 权限

需要拥有 `name` 资源的以下 [IAM](https://cloud.google.com/iam/docs?hl=zh-cn) 权限：

- `vectorsearch.dataObjects.delete`

如需了解详情，请参阅 [IAM 文档](https://cloud.google.com/iam/docs?hl=zh-cn)。
