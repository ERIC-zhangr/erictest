---
title: "Method: projects.locations.collections.indexes.patch"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes/patch?hl=zh-cn
---

更新单个索引的参数。

### HTTP 请求

`PATCH https://vectorsearch.googleapis.com/v1beta/{index.name}`

### 路径参数

| 参数 |  |
| --- | --- |
| `index.name` | `string` 标识符。资源的名称 |

### 查询参数

| 参数 |  |
| --- | --- |
| `updateMask` | `string (FieldMask format)` 可选。指定更新将在 Index 资源中覆盖的字段。updateMask 中指定的字段与资源相关，而不是与完整请求相关。如果字段在掩码中，则会被覆盖。 如果用户未提供掩码，则请求中存在的所有具有非空值的字段都会被覆盖。 以下字段支持更新： * `displayName` * `description` * `labels` * `dedicatedInfrastructure.autoscaling_spec.min_replica_count` * `dedicatedInfrastructure.autoscaling_spec.max_replica_count` 如果 `updateMask` 中提供了 `*`，则会完全替换可变字段。 这是完全限定字段名称的逗号分隔列表。示例：`"user.displayName,photo"`。 |
| `requestId` | `string` 可选。用于标识请求的可选请求 ID。您可以指定一个唯一的请求 ID，这样，在您必须重试请求时，服务器就会知道忽略该请求（如果该请求已完成）。服务器将保证在第一次完成该请求后的至少 60 分钟内避免重复处理该请求。 例如，假设在您最初发出一个请求后，该请求超时，然后您使用相同的请求 ID 再次发出该请求，那么服务器便可检查是否收到了最初那个具有该请求 ID 的操作。如果收到了，服务器便会忽略这第二个请求。这样可以防止客户端意外创建重复的承诺。 请求 ID 必须是有效的 UUID，且不支持全部由零组成的 UUID（即 00000000-0000-0000-0000-000000000000）。 |

### 请求正文

请求正文包含一个 `Index` 实例。

### 响应正文

如果成功，则响应正文包含一个 `Operation` 实例。

### 授权范围

需要以下 OAuth 范围：

- `https://www.googleapis.com/auth/cloud-platform`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。

### IAM 权限

需要拥有 `name` 资源的以下 [IAM](https://cloud.google.com/iam/docs?hl=zh-cn) 权限：

- `vectorsearch.indexes.update`

如需了解详情，请参阅 [IAM 文档](https://cloud.google.com/iam/docs?hl=zh-cn)。
