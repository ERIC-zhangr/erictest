---
title: "Method: projects.locations.collections.indexes.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes/create?hl=zh-cn
---

在给定的项目和位置中创建一个新索引。

### HTTP 请求

`POST https://vectorsearch.googleapis.com/v1beta/{parent}/indexes`

### 路径参数

| 参数 |  |
| --- | --- |
| `parent` | `string` 必需。要为其创建索引的集合的资源名称。格式：`projects/{project}/locations/{location}/collections/{collection}` |

### 查询参数

| 参数 |  |
| --- | --- |
| `indexId` | `string` 必需。要创建的索引的 ID。ID 的长度必须为 1-63 个字符，并且符合 [RFC1035](https://www.ietf.org/rfc/rfc1035.txt) 的要求。具体而言，ID 的长度必须为 1-63 个字符，并且必须与正则表达式 `[a-z](?:[-a-z0-9]{0,61}[a-z0-9])?` 匹配。 |
| `requestId` | `string` 可选。用于标识请求的可选请求 ID。您可以指定一个唯一的请求 ID，这样，在您必须重试请求时，服务器就会知道忽略该请求（如果该请求已完成）。服务器将保证在第一次完成该请求后的至少 60 分钟内避免重复处理该请求。 例如，假设在您最初发出一个请求后，该请求超时，然后您使用相同的请求 ID 再次发出该请求，那么服务器便可检查是否收到了最初那个具有该请求 ID 的操作。如果收到了，服务器便会忽略这第二个请求。这样可以防止客户端意外创建重复的承诺。 请求 ID 必须是有效的 UUID，且不支持全部由零组成的 UUID（即 00000000-0000-0000-0000-000000000000）。 |

### 请求正文

请求正文包含一个 `Index` 实例。

### 响应正文

如果成功，响应正文将包含一个新创建的 `Operation` 实例。

### 授权范围

需要以下 OAuth 范围：

- `https://www.googleapis.com/auth/cloud-platform`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。

### IAM 权限

需要拥有 `parent` 资源的以下 [IAM](https://cloud.google.com/iam/docs?hl=zh-cn) 权限：

- `vectorsearch.indexes.create`

如需了解详情，请参阅 [IAM 文档](https://cloud.google.com/iam/docs?hl=zh-cn)。
