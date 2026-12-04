---
title: "Method: projects.locations.collections.dataObjects.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.dataObjects/create?hl=zh-cn
---

创建 dataObject。

### HTTP 请求

`POST https://vectorsearch.googleapis.com/v1/{parent}/dataObjects`

### 路径参数

| 参数 |  |
| --- | --- |
| `parent` | `string` 必需。要在其中创建 DataObject 的 Collection 的资源名称。格式：`projects/{project}/locations/{location}/collections/{collection}` |

### 查询参数

| 参数 |  |
| --- | --- |
| `dataObjectId` | `string` 必需。要创建的 dataObject 的 ID。ID 的长度必须为 1-63 个字符，并且符合 [RFC1035](https://www.ietf.org/rfc/rfc1035.txt) 的要求。具体而言，ID 的长度必须为 1-63 个字符，并且必须与正则表达式 `[a-z](?:[-a-z0-9]{0,61}[a-z0-9])?` 匹配。 |

### 请求正文

请求正文包含一个 `DataObject` 实例。

### 响应正文

如果成功，响应正文将包含一个新创建的 `DataObject` 实例。

### 授权范围

需要以下 OAuth 范围：

- `https://www.googleapis.com/auth/cloud-platform`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。

### IAM 权限

需要拥有 `parent` 资源的以下 [IAM](https://cloud.google.com/iam/docs?hl=zh-cn) 权限：

- `vectorsearch.dataObjects.create`

如需了解详情，请参阅 [IAM 文档](https://cloud.google.com/iam/docs?hl=zh-cn)。
