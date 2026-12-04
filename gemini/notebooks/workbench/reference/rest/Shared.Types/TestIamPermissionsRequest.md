---
title: "TestIamPermissionsRequest"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/TestIamPermissionsRequest?hl=zh-cn
---

`instances.testIamPermissions` 方法的请求消息。

| JSON 表示法 |
| --- |
| ``` { "resource": string, "permissions": [ string ] } ``` |

| 字段 |  |
| --- | --- |
| `resource` | `string` 必需字段：要为其请求政策详情的资源。如需了解此字段的适当值，请参阅[资源名称](https://cloud.google.com/apis/design/resource_names?hl=zh-cn)。 |
| `permissions[]` | `string` 要用于检查 `resource` 的权限集。不允许使用带通配符（例如 `*` 或 `storage.*`）的权限。如需了解详情，请参阅 [IAM 概览](https://cloud.google.com/iam/docs/overview?hl=zh-cn#permissions)。 |
