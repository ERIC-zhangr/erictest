---
title: "Method: projects.locations.operations.delete"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.operations/delete?hl=zh-cn
---

删除长时间运行的操作。此方法只是表明客户端不再关注操作结果，而不会取消操作。如果服务器不支持此方法，则会返回 `google.rpc.Code.UNIMPLEMENTED`。

### HTTP 请求

`DELETE https://notebooks.googleapis.com/v1/{name}`

### 路径参数

| 参数 |  |
| --- | --- |
| `name` | `string` 要删除的操作资源的名称。 |

### 请求正文

请求正文必须为空。

### 响应正文

如果成功，则响应正文为空的 JSON 对象。

### 授权范围

需要以下 OAuth 范围之一：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/notebooks`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。
