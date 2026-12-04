---
title: "Method: projects.locations.instances.getIamPolicy"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/getIamPolicy?hl=zh-cn
---

获取资源的访问权限控制政策。如果资源存在但未设置政策，则返回空政策。

### HTTP 请求

`GET https://notebooks.googleapis.com/v1/{resource}:getIamPolicy`

### 路径参数

| 参数 |  |
| --- | --- |
| `resource` | `string` 必需字段：要为其请求政策的资源。如需了解此字段的适当值，请参阅[资源名称](https://cloud.google.com/apis/design/resource_names?hl=zh-cn)。 |

### 查询参数

| 参数 |  |
| --- | --- |
| `options` | `object (GetPolicyOptions)` 可选：用于指定 `instances.getIamPolicy` 选项的 `GetPolicyOptions` 对象。 |

### 请求正文

请求正文必须为空。

### 响应正文

如果成功，则响应正文包含一个 `Policy` 实例。

### 授权范围

需要以下 OAuth 范围之一：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/notebooks`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。
