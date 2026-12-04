---
title: "GetIamPolicyRequest"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/GetIamPolicyRequest?hl=zh-cn
---

`instances.getIamPolicy` 方法的请求消息。

| JSON 表示法 |
| --- |
| ``` GetPolicyOptions ``` |

| 字段 |  |
| --- | --- |
| `resource` | `string` 必需字段：要为其请求政策的资源。如需了解此字段的适当值，请参阅[资源名称](https://cloud.google.com/apis/design/resource_names?hl=zh-cn)。 |
| `options` | `object (GetPolicyOptions)` 可选：用于指定 `instances.getIamPolicy` 选项的 `GetPolicyOptions` 对象。 |

## GetPolicyOptions

封装提供给 instances.getIamPolicy 的设置。

| JSON 表示 |
| --- |
| ``` { "requestedPolicyVersion": integer } ``` |

| 字段 |  |
| --- | --- |
| `requestedPolicyVersion` | `integer` 可选。将用于设置政策格式的最高政策版本。 有效值包括 0、1 和 3。指定无效值的请求将被拒绝。 对具有任何条件角色绑定的政策的请求必须指定版本 3。没有任何条件角色绑定的政策可以指定任何有效值，也可以不设置该字段。 响应中的政策可能会使用您指定的政策版本，也可能会使用较低的政策版本。例如，如果您指定版本 3，但政策没有任何条件角色绑定，则响应将使用版本 1。 如需了解哪些资源支持在其 IAM 政策中使用条件，请参阅 [IAM 文档](https://cloud.google.com/iam/help/conditions/resource-policies?hl=zh-cn)。 |
