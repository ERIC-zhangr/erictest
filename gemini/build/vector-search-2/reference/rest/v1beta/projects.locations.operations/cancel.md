---
title: "Method: projects.locations.operations.cancel"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.operations/cancel?hl=zh-cn
---

对长时间运行的操作启动异步取消。服务器会尽全力取消操作，但不能保证一定成功。如果服务器不支持此方法，则会返回 `google.rpc.Code.UNIMPLEMENTED`。客户端可以使用 `Operations.GetOperation` 或其他方法来检查操作是已成功取消还是仍然完成了。成功取消后，操作不会被删除，而会变成一个具有 `Operation.error` 值且 `google.rpc.Status.code` 为 `1`（对应于 `Code.CANCELLED`）的操作。

### HTTP 请求

`POST https://vectorsearch.googleapis.com/v1beta/{name}:cancel`

### 路径参数

| 参数 |  |
| --- | --- |
| `name` | `string` 要取消的操作资源的名称。 |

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

- `vectorsearch.operations.cancel`

如需了解详情，请参阅 [IAM 文档](https://cloud.google.com/iam/docs?hl=zh-cn)。
