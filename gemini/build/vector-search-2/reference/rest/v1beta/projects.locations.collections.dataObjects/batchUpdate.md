---
title: "Method: projects.locations.collections.dataObjects.batchUpdate"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchUpdate?hl=zh-cn
---

批量更新 dataObject。

### HTTP 请求

`POST https://vectorsearch.googleapis.com/v1beta/{parent}/dataObjects:batchUpdate`

### 路径参数

| 参数 |  |
| --- | --- |
| `parent` | `string` 必需。要更新其中 DataObject 的 Collection 的资源名称。格式：`projects/{project}/locations/{location}/collections/{collection}`。UpdateDataObjectRequest 消息中的父级字段必须与此字段匹配。 |

### 请求正文

请求正文中包含结构如下的数据：

| JSON 表示法 |
| --- |
| ``` UpdateDataObjectRequest ``` |

| 字段 |  |
| --- | --- |
| `requests[]` | `object (UpdateDataObjectRequest)` 必需。指定要更新的资源的请求消息。一个批次最多可以更新 1000 个 DataObject。 |

### 响应正文

如果成功，则响应正文为空。

### 授权范围

需要以下 OAuth 范围：

- `https://www.googleapis.com/auth/cloud-platform`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。

### IAM 权限

需要拥有 `parent` 资源的以下 [IAM](https://cloud.google.com/iam/docs?hl=zh-cn) 权限：

- `vectorsearch.dataObjects.update`

如需了解详情，请参阅 [IAM 文档](https://cloud.google.com/iam/docs?hl=zh-cn)。

## UpdateDataObjectRequest

`DataObjectService.UpdateDataObject` 的请求消息。

| JSON 表示法 |
| --- |
| ``` DataObject ``` |

| 字段 |  |
| --- | --- |
| `dataObject` | `object (DataObject)` 必需。用于替换服务器上资源的 DataObject。 |
| `updateMask` | `string (FieldMask format)` 可选。更新掩码适用于该资源。请参阅 `google.protobuf.FieldMask`。 这是完全限定字段名称的逗号分隔列表。示例：`"user.displayName,photo"`。 |
