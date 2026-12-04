---
title: "Method: projects.locations.instances.start"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/start?hl=zh-cn
---

启动笔记本实例。

### HTTP 请求

`POST https://notebooks.googleapis.com/v1/{name}:start`

### 路径参数

| 参数 |  |
| --- | --- |
| `name` | `string` 必需。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` 必须对指定的资源 `name` 具有以下 [IAM](https://cloud.google.com/iam/docs/?hl=zh-cn) 权限才能进行授权： - `notebooks.instances.start` |

### 请求正文

请求正文必须为空。

### 响应正文

如果成功，则响应正文包含一个 `Operation` 实例。

### 授权范围

需要以下 OAuth 范围之一：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/notebooks`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。
