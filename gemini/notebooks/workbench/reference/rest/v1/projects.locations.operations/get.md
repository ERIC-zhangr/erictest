---
title: "Method: projects.locations.operations.get"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.operations/get?hl=zh-cn
---

获取长时间运行的操作的最新状态。客户端可以使用此方法，按 API 服务建议的时间间隔来轮询操作结果。

### HTTP 请求

`GET https://notebooks.googleapis.com/v1/{name}`

### 路径参数

| 参数 |  |
| --- | --- |
| `name` | `string` 操作资源的名称。 |

### 请求正文

请求正文必须为空。

### 响应正文

如果成功，则响应正文包含一个 `Operation` 实例。

### 授权范围

需要以下 OAuth 范围之一：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/notebooks`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。
