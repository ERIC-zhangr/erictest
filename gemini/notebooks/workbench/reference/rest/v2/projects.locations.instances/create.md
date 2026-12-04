---
title: "Method: projects.locations.instances.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/create?hl=zh-cn
---

在给定的项目和位置中创建一个新实例。

### HTTP 请求

`POST https://notebooks.googleapis.com/v2/{parent}/instances`

### 路径参数

| 参数 |  |
| --- | --- |
| `parent` | `string` 必需。格式：`parent=projects/{projectId}/locations/{location}` 必须对指定的资源 `parent` 具有以下 [IAM](https://cloud.google.com/iam/docs/?hl=zh-cn) 权限才能进行授权： - `notebooks.instances.create` |

### 查询参数

| 参数 |  |
| --- | --- |
| `instanceId` | `string` 必需。相应实例的用户定义的唯一 ID。 |
| `requestId` | `string` 可选。幂等请求 UUID。 |

### 请求正文

请求正文包含一个 `Instance` 实例。

### 响应正文

如果成功，响应正文将包含一个新创建的 `Operation` 实例。

### 授权范围

需要以下 OAuth 范围之一：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/notebooks`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。
