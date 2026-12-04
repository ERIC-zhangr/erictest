---
title: "Method: projects.locations.collections.dataObjects.batchCreate"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchCreate?hl=zh-cn
---

创建一批 dataObject。

### HTTP 请求

`POST https://vectorsearch.googleapis.com/v1beta/{parent}/dataObjects:batchCreate`

### 路径参数

| 参数 |  |
| --- | --- |
| `parent` | `string` 必需。要在其中创建 DataObject 的集合的资源名称。格式：`projects/{project}/locations/{location}/collections/{collection}`。CreateDataObjectRequest 消息中的父级字段必须与此字段匹配。 |

### 请求正文

请求正文中包含结构如下的数据：

| JSON 表示法 |
| --- |
| ``` CreateDataObjectRequest ``` |

| 字段 |  |
| --- | --- |
| `requests[]` | `object (CreateDataObjectRequest)` 必需。指定要创建的资源的请求消息。一个批次最多可以创建 1,000 个 DataObject。 |

### 响应正文

`DataObjectService.BatchCreateDataObjects` 的响应消息。

如果成功，响应正文将包含结构如下的数据：

| JSON 表示法 |
| --- |
| ``` DataObject ``` |

| 字段 |  |
| --- | --- |
| `dataObjects[]` | `object (DataObject)` 仅限输出。已创建 DataObject。 |

### 授权范围

需要以下 OAuth 范围：

- `https://www.googleapis.com/auth/cloud-platform`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。

### IAM 权限

需要拥有 `parent` 资源的以下 [IAM](https://cloud.google.com/iam/docs?hl=zh-cn) 权限：

- `vectorsearch.dataObjects.create`

如需了解详情，请参阅 [IAM 文档](https://cloud.google.com/iam/docs?hl=zh-cn)。

## CreateDataObjectRequest

`DataObjectService.CreateDataObject` 的请求消息。

| JSON 表示法 |
| --- |
| ``` DataObject ``` |

| 字段 |  |
| --- | --- |
| `parent` | `string` 必需。要在其中创建 DataObject 的 Collection 的资源名称。格式：`projects/{project}/locations/{location}/collections/{collection}` |
| `dataObjectId` | `string` 必需。要创建的 dataObject 的 ID。ID 的长度必须为 1-63 个字符，并且符合 [RFC1035](https://www.ietf.org/rfc/rfc1035.txt) 的要求。具体而言，长度必须为 1-63 个字符，并且必须与正则表达式 `[a-z](?:[-a-z0-9]{0,61}[a-z0-9])?` 匹配。 |
| `dataObject` | `object (DataObject)` 必需。要创建的 DataObject。 |
