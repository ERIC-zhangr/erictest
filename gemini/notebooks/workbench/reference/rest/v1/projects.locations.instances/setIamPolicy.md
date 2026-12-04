---
title: "Method: projects.locations.instances.setIamPolicy"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/setIamPolicy?hl=zh-cn
---

设置对指定资源的访问权限控制政策。替换任何现有政策。

可以返回 `NOT_FOUND`、`INVALID_ARGUMENT`、`PERMISSION_DENIED` 错误。

### HTTP 请求

`POST https://notebooks.googleapis.com/v1/{resource}:setIamPolicy`

### 路径参数

| 参数 |  |
| --- | --- |
| `resource` | `string` 必需：要为其指定政策的资源。如需了解此字段的适当值，请参阅[资源名称](https://cloud.google.com/apis/design/resource_names?hl=zh-cn)。 |

### 请求正文

请求正文中包含结构如下的数据：

| JSON 表示法 |
| --- |
| ``` Policy ``` |

| 字段 |  |
| --- | --- |
| `policy` | `object (Policy)` 必需：要应用于 `resource` 的完整政策。政策的大小限制为几十 KB。空政策是有效的政策，但可能被某些 Google Cloud 服务（例如项目）拒绝。 |

### 响应正文

如果成功，则响应正文包含一个 `Policy` 实例。

### 授权范围

需要以下 OAuth 范围之一：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/notebooks`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。
