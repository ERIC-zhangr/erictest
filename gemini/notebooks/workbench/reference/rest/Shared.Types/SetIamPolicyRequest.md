---
title: "SetIamPolicyRequest"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/SetIamPolicyRequest?hl=zh-cn
---

`instances.setIamPolicy` 方法的请求消息。

| JSON 表示法 |
| --- |
| ``` Policy ``` |

| 字段 |  |
| --- | --- |
| `resource` | `string` 必需：要为其指定政策的资源。如需了解此字段的适当值，请参阅[资源名称](https://cloud.google.com/apis/design/resource_names?hl=zh-cn)。 |
| `policy` | `object (Policy)` 必需：要应用于 `resource` 的完整政策。政策的大小限制为几十 KB。空政策是有效的政策，但可能被某些 Google Cloud 服务（例如项目）拒绝。 |
