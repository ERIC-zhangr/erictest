---
title: "Anthropic managed Claude API 审核日志记录"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/audit-logging?hl=zh-cn
---

借助 Anthropic managed Claude API 的 Cloud Audit Logs，您可以跟踪对资源执行的管理和数据访问操作，从而监控访问和配置更改。您可以在 Logs Explorer 中查询这些日志，并查看哪些 Anthropic managed Claude API API 方法会生成 Cloud Audit Logs。

如需详细了解 Cloud Audit Logs，请参阅以下文档：

- [审核日志类型](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#types)
- [审核日志条目结构](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#audit_log_entry_structure)
- [存储和路由审核日志](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#storing_and_routing_audit_logs)
- [Cloud Logging 价格摘要](https://docs.cloud.google.com/stackdriver/pricing?hl=zh-cn#logs-pricing-summary)
- [启用数据访问审核日志](https://docs.cloud.google.com/logging/docs/audit/configure-data-access?hl=zh-cn)

## 服务名称

如需查看 Anthropic managed Claude API 审计日志，请执行以下操作：

1. 在 Google Cloud 控制台中，前往 Logs Explorer 页面：

   [转到日志浏览器](https://console.cloud.google.com/logs/query?hl=zh-cn)
2. 将以下查询复制并粘贴到Logs Explorer的**查询**字段中，然后点击**运行查询**。

   ```gdscript
       protoPayload.serviceName="claude.googleapis.com"

   ```

## 方法（按权限类型）

每个 IAM 权限都有一个 `type` 属性，该属性的值是一个枚举，可以是以下四个值之一：`ADMIN_READ`、`ADMIN_WRITE`、`DATA_READ` 或 `DATA_WRITE`。在您调用某个方法时，Anthropic managed Claude API 会生成一个审核日志，其类别取决于执行该方法所需权限的 `type` 属性。需要 IAM 权限且 `type` 属性值为 `DATA_READ`、`DATA_WRITE` 或 `ADMIN_READ` 的方法会生成[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)审核日志。需要 IAM 权限且 `type` 属性值为 `ADMIN_WRITE` 的方法会生成[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)审核日志。

以下列表中标记为 (LRO) 的 API 方法是长时间运行的操作 (LRO)。
这些方法通常会生成两个审核日志条目：一个在操作开始时生成，另一个在操作结束时生成。如需了解详情，请参阅[长时间运行的操作的审核日志](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)。

| 权限类型 | 方法 |
| --- | --- |
| `ADMIN_READ` | `google.cloud.ai.claude.v1.ClaudeManagementService.GetClaudeOrganization` `google.longrunning.Operations.GetOperation` `google.longrunning.Operations.ListOperations` |
| `ADMIN_WRITE` | `google.cloud.ai.claude.v1.ClaudeGatewayService.InvokeClaudeOrganization` `google.cloud.ai.claude.v1.ClaudeManagementService.ActivateClaudeOrganization` (LRO) `google.cloud.ai.claude.v1.ClaudeManagementService.GenerateConsoleAdminUrl` `google.longrunning.Operations.CancelOperation` `google.longrunning.Operations.DeleteOperation` |
| `DATA_WRITE` | `google.cloud.ai.claude.v1.ClaudeGatewayService.InvokeWorkspace` |

## API 接口审核日志

如需了解如何针对每种方法评估权限以及评估哪些权限，请参阅 Anthropic managed Claude API 的 Identity and Access Management 文档。

### `google.cloud.ai.claude.v1.ClaudeGatewayService`

以下审核日志与属于 `google.cloud.ai.claude.v1.ClaudeGatewayService` 的方法相关联。

#### `InvokeClaudeOrganization`

- **方法**：`google.cloud.ai.claude.v1.ClaudeGatewayService.InvokeClaudeOrganization`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：如需了解权限，请参阅 IAM 文档。
- **方法是长时间运行的操作或流式传输操作**：

  [**流式传输 RPC**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#streaming)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.ai.claude.v1.ClaudeGatewayService.InvokeClaudeOrganization"`

#### `InvokeWorkspace`

- **方法**：`google.cloud.ai.claude.v1.ClaudeGatewayService.InvokeWorkspace`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `claude.googleapis.com/messages.create - DATA_WRITE`

- **方法是长时间运行的操作或流式传输操作**：

  [**流式传输 RPC**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#streaming)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.ai.claude.v1.ClaudeGatewayService.InvokeWorkspace"`

### `google.cloud.ai.claude.v1.ClaudeManagementService`

以下审核日志与属于 `google.cloud.ai.claude.v1.ClaudeManagementService` 的方法相关联。

#### `ActivateClaudeOrganization`

- **方法**：`google.cloud.ai.claude.v1.ClaudeManagementService.ActivateClaudeOrganization`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `claude.claudeOrganizations.activate - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：[**长时间运行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs?hl=zh-cn#lro)
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.ai.claude.v1.ClaudeManagementService.ActivateClaudeOrganization"`

#### `GenerateConsoleAdminUrl`

- **方法**：`google.cloud.ai.claude.v1.ClaudeManagementService.GenerateConsoleAdminUrl`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `claude.claudeOrganizations.generateConsoleAdminUrl - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.ai.claude.v1.ClaudeManagementService.GenerateConsoleAdminUrl"`

#### `GetClaudeOrganization`

- **方法**：`google.cloud.ai.claude.v1.ClaudeManagementService.GetClaudeOrganization`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `claude.claudeOrganizations.get - ADMIN_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.cloud.ai.claude.v1.ClaudeManagementService.GetClaudeOrganization"`

### `google.longrunning.Operations`

以下审核日志与属于 `google.longrunning.Operations` 的方法相关联。

#### `CancelOperation`

- **方法**：`google.longrunning.Operations.CancelOperation`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `claude.operations.cancel - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.longrunning.Operations.CancelOperation"`

#### `DeleteOperation`

- **方法**：`google.longrunning.Operations.DeleteOperation`
- **审核日志类型**：[管理员活动](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#admin-activity)
- **权限**：

  - `claude.operations.delete - ADMIN_WRITE`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.longrunning.Operations.DeleteOperation"`

#### `GetOperation`

- **方法**：`google.longrunning.Operations.GetOperation`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `claude.operations.get - ADMIN_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.longrunning.Operations.GetOperation"`

#### `ListOperations`

- **方法**：`google.longrunning.Operations.ListOperations`
- **审核日志类型**：[数据访问](https://docs.cloud.google.com/logging/docs/audit?hl=zh-cn#data-access)
- **权限**：

  - `claude.operations.list - ADMIN_READ`

- **方法是长时间运行的操作或流式传输操作**：否。
- **此方法的过滤条件**：`protoPayload.methodName="google.longrunning.Operations.ListOperations"`
