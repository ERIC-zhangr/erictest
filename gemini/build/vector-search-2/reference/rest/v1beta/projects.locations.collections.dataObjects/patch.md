---
title: "Method: projects.locations.collections.dataObjects.patch"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/patch?hl=zh-cn
---

更新 dataObject。

### HTTP 请求

`PATCH https://vectorsearch.googleapis.com/v1beta/{dataObject.name}`

### 路径参数

| 参数 |  |
| --- | --- |
| `dataObject.name` | `string` 标识符。dataObject 的完全限定资源名称。 格式：`projects/{project}/locations/{location}/collections/{collection}/dataObjects/{dataObjectId}` dataObjectId 的长度必须为 1-63 个字符，并且符合 [RFC1035](https://www.ietf.org/rfc/rfc1035.txt) 的要求。 |

### 查询参数

| 参数 |  |
| --- | --- |
| `updateMask` | `string (FieldMask format)` 可选。更新掩码适用于该资源。请参阅 `google.protobuf.FieldMask`。 这是完全限定字段名称的逗号分隔列表。示例：`"user.displayName,photo"`。 |

### 请求正文

请求正文包含一个 `DataObject` 实例。

### 响应正文

如果成功，则响应正文包含一个 `DataObject` 实例。

### 授权范围

需要以下 OAuth 范围：

- `https://www.googleapis.com/auth/cloud-platform`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。

### IAM 权限

需要拥有 `name` 资源的以下 [IAM](https://cloud.google.com/iam/docs?hl=zh-cn) 权限：

- `vectorsearch.dataObjects.update`

如需了解详情，请参阅 [IAM 文档](https://cloud.google.com/iam/docs?hl=zh-cn)。
