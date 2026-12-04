---
title: "Method: projects.locations.operations.list"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.operations/list?hl=zh-cn
---

列出与请求中指定的过滤条件匹配的操作。如果服务器不支持此方法，则会返回 `UNIMPLEMENTED`。

### HTTP 请求

`GET https://vectorsearch.googleapis.com/v1beta/{name}/operations`

### 路径参数

| 参数 |  |
| --- | --- |
| `name` | `string` 操作的父级资源名称。 |

### 查询参数

| 参数 |  |
| --- | --- |
| `filter` | `string` 标准列表过滤条件。 |
| `pageSize` | `integer` 标准列表页面大小。 |
| `pageToken` | `string` 标准列表页面令牌。 |
| `returnPartialSuccess` | `boolean` 如果设置为 `true`，则可访问的操作会正常返回，而不可访问的操作会在 `ListOperationsResponse.unreachable` 字段中返回。 仅在跨集合读取时才能设置为 `true`。例如，当 `parent` 设置为 `"projects/example/locations/-"` 时。 默认情况下不支持此字段，除非在特定于服务或产品的文档中另有明确说明，否则设置此字段将导致 `UNIMPLEMENTED` 错误。 |

### 请求正文

请求正文必须为空。

### 响应正文

如果成功，则响应正文包含一个 `ListOperationsResponse` 实例。

### 授权范围

需要以下 OAuth 范围：

- `https://www.googleapis.com/auth/cloud-platform`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。

### IAM 权限

需要拥有 `name` 资源的以下 [IAM](https://cloud.google.com/iam/docs?hl=zh-cn) 权限：

- `vectorsearch.operations.list`

如需了解详情，请参阅 [IAM 文档](https://cloud.google.com/iam/docs?hl=zh-cn)。
