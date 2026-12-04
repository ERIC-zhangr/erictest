---
title: "Method: projects.locations.dataStores.delete"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.dataStores/delete?hl=zh-cn
---

删除单个 DataStore。

### HTTP 请求

`DELETE https://vectorsearch.googleapis.com/v1beta/{name}`

### 路径参数

| 参数 |  |
| --- | --- |
| `name` | `string` 必需。资源的名称 |

### 查询参数

| 参数 |  |
| --- | --- |
| `requestId` | `string` 可选。用于标识请求的可选请求 ID。您可以指定一个唯一的请求 ID，这样，在您必须重试请求时，服务器就会知道忽略该请求（如果该请求已完成）。服务器至少可以保证在第一次完成该请求后的 60 分钟内避免重复处理该请求。 例如，假设在您最初发出一个请求后，该请求超时，然后您使用相同的请求 ID 再次发出该请求，那么服务器便可检查是否收到了最初那个具有该请求 ID 的操作。如果收到了，服务器便会忽略这第二个请求。这样可以防止客户端意外创建重复的承诺。 请求 ID 必须是有效的 UUID，且不支持全部由零组成的 UUID（即 00000000-0000-0000-0000-000000000000）。 |
| `force` | `boolean` 可选。如果设置为 true，则此数据存储区中的所有文档也会被删除。（否则，只有当 DataStore 没有任何 Document 时，请求才会生效。） |
| `backingCollectionDeleted` | `boolean` 可选。如果设置为 true，则数据存储区自动创建的后备集合将与数据存储区一起销毁，并强制删除其 DataObject 和索引。默认值为 false，即保留集合，以便其 DataObject 继续提供服务。如果保留的集合存在，则无法再次创建具有相同 ID 的 DataStore。 |

### 请求正文

请求正文必须为空。

### 响应正文

如果成功，则响应正文包含一个 `Operation` 实例。

### 授权范围

需要以下 OAuth 范围之一：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/vectorsearch`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。
