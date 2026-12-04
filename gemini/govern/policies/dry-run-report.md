---
title: "审核各项控制措施的试运行政策违规行为"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/dry-run-report?hl=zh-cn
---

在 Identity-Aware Proxy 中设置审核优先的受管控着陆区时，您可以先在试运行（仅审核）模式下部署访问权限、内容安全和边界控制。在试运行模式下，每个控制措施都会评估人工客服流量，并将违规记录写入 Cloud Logging，而不会阻止请求。

本页面介绍了企业安全和治理管理员如何在将政策切换为主动强制执行之前，在 Observability Analytics 或 BigQuery 中查询跨控件的试运行日志，并生成合并的“本应被屏蔽”违规报告。

## 各种控制措施的试运行和实施模式

审核优先 IAP 着陆区通常会在网关、内容和网络边界层结合使用政策控制。下表总结了如何为每个控制配置和记录试运行模式和主动强制执行：

| 治理控制 | 试运行（仅审核）配置 | 有效强制执行配置 | 日志流 (`logName`) |
| --- | --- | --- | --- |
| Agent Gateway 上的 [Identity and Access Management (IAM) Unified Access Policies (UAP)](configure-iam-policies-uap.md)（由 Identity-Aware Proxy [IAP] 评估） | **Google Cloud 控制台**：在**访问权限授权**下选择**仅审核**。 **Google Cloud CLI、API 或 Terraform**：在授权扩展 `metadata` 块中设置 `iamEnforcementMode: "DRY_RUN"`。 | **Google Cloud 控制台**：选择**强制执行政策**（在创建网关时写入 `iamEnforcementMode: "ENFORCED"`，或在更新现有网关时移除 `iamEnforcementMode`）。 **gcloud CLI、API 或 Terraform**：从 `metadata` 块中移除 `iamEnforcementMode` 字段。 | `projects/PROJECT_ID/logs/cloudaudit.googleapis.com%2Fdata_access` |
| Agent Gateway 上的[语义治理政策](configure-semantic-governance.md) | 在授权扩展程序 `metadata` 代码块中设置 `sgpEnforcementMode: "DRY_RUN"`。 | 从 `metadata` 中移除 `sgpEnforcementMode`，或设置 `sgpEnforcementMode: "ENFORCE"`。 | `projects/PROJECT_ID/logs/semantic-governance-policy` |
| Agent Gateway 上的 [Model Armor 内容安全](../configure-model-armor.md) | 在 Model Armor 模板上设置 `template_metadata.enforcement_type: "INSPECT_ONLY"` 和 `template_metadata.log_sanitize_operations: true`。 | 在 Model Armor 模板上设置 `template_metadata.enforcement_type: "INSPECT_AND_BLOCK"`。 | `projects/PROJECT_ID/logs/modelarmor.googleapis.com%2Fsanitize_operations` |
| [VPC Service Controls 服务边界](https://docs.cloud.google.com/vpc-service-controls/docs/manage-dry-run-configurations?hl=zh-cn) | 创建或更新试运行服务边界配置（`spec` 块，带有 `useExplicitDryRunSpec: true`）。 | 使用 `gcloud access-context-manager perimeters dry-run enforce` 强制执行边界试运行配置。 | `projects/PROJECT_ID/logs/cloudaudit.googleapis.com%2Fpolicy` |
| [Organization Policy Service 限制条件](https://docs.cloud.google.com/organization-policy/test-policies?hl=zh-cn) | 使用试运行规范（使用 `--dry-run` 标志的 `dryRunSpec`）创建或更新组织政策。 | 将政策规范作为强制执行的 `spec` 应用。 | `projects/PROJECT_ID/logs/cloudaudit.googleapis.com%2Fpolicy` |

### 了解界面和 API 中的 `iamEnforcementMode` 值

为 Agent Gateway 配置 IAP 授权扩展时，您可能会遇到不同的行为，具体取决于您是在 Google Cloud 控制台中管理扩展，还是通过 gcloud CLI、Terraform 和 REST API 管理扩展：

- **试运行（仅限审核）模式**： Google Cloud 控制台（当您选择**仅限审核**时）和 gcloud CLI 都会在授权扩展 `metadata` 映射中设置 `iamEnforcementMode: "DRY_RUN"`。
- **实施模式**：当您在Google Cloud 控制台中选择**强制执行政策**时，控制台会在创建网关时将 `iamEnforcementMode: "ENFORCED"` 写入授权扩展 `metadata` 映射，或在更新现有网关时从 `metadata` 中删除 `iamEnforcementMode` 键。不过，IAP 第一方 API 验证器会拒绝除 `"DRY_RUN"` 之外的任何显式 `iamEnforcementMode` 值。在运行时，只要省略 `iamEnforcementMode` 或不等于 `"DRY_RUN"`，数据平面就会强制执行政策。

使用 gcloud CLI、Terraform 或 REST API 管理授权扩展时，请始终通过从 `metadata` 块中移除 `iamEnforcementMode` 字段来启用主动强制执行。

## 准备工作

在生成跨控制试运行违规报告之前，请在 Google Cloud 项目中验证以下前提条件：

1. **启用所需的日志记录设置**：

  - **Agent Gateway 上的 IAP**：系统会为 `iap.googleapis.com` 生成 Cloud Audit Logs 数据访问日志，用于网关授权评估。
  - **Model Armor**：确保在 Model Armor 模板上将 `template_metadata.enforcement_type` 设置为 `"INSPECT_ONLY"`，并将 `template_metadata.log_sanitize_operations` 设置为 `true`，以便将检查结果写入 Logging，而不会屏蔽载荷。

2. **准备查询环境**：

  - 如需直接在 Logging 中运行 SQL 查询，请[升级 `_Default` 日志存储桶以使用 Observability Analytics](https://docs.cloud.google.com/logging/docs/buckets?hl=zh-cn#upgrade-bucket)。
  - 如需在 BigQuery 中运行 SQL 查询，请[配置日志接收器](https://docs.cloud.google.com/logging/docs/export/configure_export_v2?hl=zh-cn)，以将日志从治理项目路由到 BigQuery 数据集，或将数据集关联到启用了 Observability Analytics 的日志存储桶。

3. **验证所需的 IAM 角色**：

  - 查看 Cloud Audit Logs 数据访问日志并查询 `_Default._AllLogs`：Private Logs Viewer (`roles/logging.privateLogViewer`) 和 View Accessor (`roles/logging.viewAccessor`)。
  - 如需在 BigQuery 中查询导出的日志，请执行以下操作：BigQuery Data Viewer (`roles/bigquery.dataViewer`) 和 BigQuery Job User (`roles/bigquery.jobUser`)。

## 在 Logs Explorer 中按控制措施查询试运行违规行为

如需在 **Logs Explorer** 中检查单个试运行违规条目，请前往Google Cloud 控制台中的 [**Logs Explorer** 页面](https://console.cloud.google.com/logs?hl=zh-cn)，选择您的治理项目，然后针对要审核的控制运行过滤条件：

- **IAM UAP (`iamEnforcementMode: "DRY_RUN"`)**：查找 IAP 在试运行模式下评估 UAP 并确定访问会被拒绝 (`granted=false`) 的请求，同时仍允许请求通过网关：

  ```
  log_id("cloudaudit.googleapis.com/data_access")
  protoPayload.serviceName="iap.googleapis.com"
  protoPayload.metadata.dryRun=true
  protoPayload.authorizationInfo.granted=false
  ```

  在匹配的日志条目中，检查 `protoPayload.authenticationInfo.principalEmail` 以了解调用代理身份，检查 `protoPayload.resourceName` 以了解目标位置，检查 `protoPayload.authorizationInfo` 以了解评估的权限 (`iap.resources.egressViaIAP`)。
- **语义治理政策 (`sgpEnforcementMode: "DRY_RUN"`)**：查找在政策扩展程序以试运行模式运行时违反自然语言限制 (`verdict="DENY"`) 的工具调用：

  ```
  log_id("semantic-governance-policy")
  jsonPayload.verdict="DENY"
  ```

  在匹配的日志条目中，检查 `jsonPayload.toolName` 以查找调用的 MCP 工具，并检查 `jsonPayload.evaluations` 以查找限制条件 `id` 和 `rationale`。
- **Model Armor 内容安全 (`template_metadata.enforcement_type: "INSPECT_ONLY"`)**：在仅检查评估期间，查找与配置的内容安全或敏感数据过滤器 (`filterMatchState="MATCH_FOUND"`) 匹配的提示或工具回答：

  ```
  log_id("modelarmor.googleapis.com/sanitize_operations")
  jsonPayload.sanitizationResult.filterMatchState="MATCH_FOUND"
  ```

  在匹配的日志条目中，检查 `jsonPayload.sanitizationResult.filterResults` 以确定是哪个检测器（例如提示词注入、越狱或 Sensitive Data Protection）触发了匹配。
- **VPC Service Controls 试运行服务边界**：查找违反试运行服务边界 (`dryRun="true"`) 的入站流量或出站流量请求：

  ```
  log_id("cloudaudit.googleapis.com/policy")
  protoPayload.metadata.dryRun="true"
  protoPayload.metadata.violationReason!=""
  ```

  在匹配的日志条目中，检查 `protoPayload.metadata.violationReason`、`protoPayload.metadata.ingressViolations` 和 `protoPayload.metadata.egressViolations`。

## 生成合并的“本会被屏蔽”报告

在将控制措施转换为主动强制执行之前，请对所有治理日志流运行合并 SQL 查询，以生成在审核窗口期间本应被屏蔽的每个代理请求的单一摘要。

### Observability Analytics

1. 在 Google Cloud 控制台中，前往**可观测性分析**页面。

   [前往 Observability Analytics](https://console.cloud.google.com/logs/analytics?hl=zh-cn)
2. 将以下 SQL 查询粘贴到查询编辑器中，以汇总 IAM UAP、语义治理政策、Model Armor 和 VPC Service Controls 中的试运行违规行为：

   ```
   WITH dry_run_violations AS (
   /* 1. IAM UAPs (IAP on Agent Gateway in DRY_RUN mode) */
   SELECT
     timestamp,
     'IAM_UAP_IAP' AS control_layer,
     IFNULL(
       proto_payload.audit_log.authentication_info.principal_email,
       JSON_VALUE(proto_payload.audit_log.authentication_info.third_party_principal, '$.payload.sub')
     ) AS principal_or_agent,
     proto_payload.audit_log.resource_name AS target_or_tool,
     CONCAT(
       'Permission denied in dry-run: ',
       IFNULL(auth.permission, 'iap.resources.egressViaIAP')
     ) AS violation_detail
   FROM
     `PROJECT_ID.global._Default._AllLogs`
   LEFT JOIN
     UNNEST(proto_payload.audit_log.authorization_info) AS auth
   WHERE
     log_id = 'cloudaudit.googleapis.com/data_access'
     AND proto_payload.audit_log.service_name = 'iap.googleapis.com'
     AND JSON_VALUE(proto_payload.audit_log.metadata, '$.dryRun') = 'true'
     AND IFNULL(auth.granted, FALSE) = FALSE

   UNION ALL

   /* 2. Semantic Governance policies (sgpEnforcementMode: DRY_RUN) */
   SELECT
     timestamp,
     'SEMANTIC_GOVERNANCE' AS control_layer,
     IFNULL(
       JSON_VALUE(json_payload, '$.agentId'),
       JSON_VALUE(resource.labels, '$.gateway_name')
     ) AS principal_or_agent,
     IFNULL(JSON_VALUE(json_payload, '$.toolName'), 'mcp_tool_call') AS target_or_tool,
     CONCAT(
       'Verdict DENY: ',
       IFNULL(JSON_VALUE(json_payload, '$.evaluations[0].rationale'), 'Constraint violation')
     ) AS violation_detail
   FROM
     `PROJECT_ID.global._Default._AllLogs`
   WHERE
     log_id = 'semantic-governance-policy'
     AND JSON_VALUE(json_payload, '$.verdict') = 'DENY'

   UNION ALL

   /* 3. Model Armor content security (INSPECT_ONLY template matches) */
   SELECT
     timestamp,
     'MODEL_ARMOR' AS control_layer,
     IFNULL(
       JSON_VALUE(resource.labels, '$.template_id'),
       'model_armor_template'
     ) AS principal_or_agent,
     IFNULL(
       JSON_VALUE(resource.labels, '$.location'),
       'sanitize_operation'
     ) AS target_or_tool,
     CONCAT(
       'Filter match state: ',
       IFNULL(JSON_VALUE(json_payload, '$.sanitizationResult.filterMatchState'), 'MATCH_FOUND')
     ) AS violation_detail
   FROM
     `PROJECT_ID.global._Default._AllLogs`
   WHERE
     log_id = 'modelarmor.googleapis.com/sanitize_operations'
     AND JSON_VALUE(json_payload, '$.sanitizationResult.filterMatchState') = 'MATCH_FOUND'

   UNION ALL

   /* 4. VPC Service Controls dry-run service perimeters */
   SELECT
     timestamp,
     'VPC_SERVICE_CONTROLS' AS control_layer,
     proto_payload.audit_log.authentication_info.principal_email AS principal_or_agent,
     proto_payload.audit_log.resource_name AS target_or_tool,
     CONCAT(
       'Perimeter violation: ',
       IFNULL(JSON_VALUE(proto_payload.audit_log.metadata, '$.violationReason'), 'DRY_RUN_VIOLATION')
     ) AS violation_detail
   FROM
     `PROJECT_ID.global._Default._AllLogs`
   WHERE
     log_id = 'cloudaudit.googleapis.com/policy'
     AND JSON_VALUE(proto_payload.audit_log.metadata, '$.dryRun') = 'true'
     AND JSON_VALUE(proto_payload.audit_log.metadata, '$.violationReason') IS NOT NULL
   )
   SELECT
   control_layer,
   principal_or_agent,
   target_or_tool,
   violation_detail,
   COUNT(*) AS would_have_blocked_count,
   MIN(timestamp) AS first_seen,
   MAX(timestamp) AS last_seen
   FROM
   dry_run_violations
   WHERE
   timestamp >= TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 7 DAY)
   GROUP BY
   control_layer,
   principal_or_agent,
   target_or_tool,
   violation_detail
   ORDER BY
   would_have_blocked_count DESC,
   last_seen DESC;
   ```

   将 `PROJECT_ID` 替换为您的 Google Cloud项目 ID。
3. 点击**运行查询**。

### BigQuery（关联的数据集）

如果您将 BigQuery 数据集关联到启用了 Observability Analytics 的 `_Default` 日志存储桶，则可以通过引用关联的 `_AllLogs` 表，在 **BigQuery Studio** 编辑器中运行相同的跨控件查询：

1. 在 Google Cloud 控制台中，前往 **BigQuery** 页面。

   [转到 BigQuery](https://console.cloud.google.com/bigquery?hl=zh-cn)
2. 在查询编辑器中，运行**Observability Analytics**标签页中的查询，并将 `PROJECT_ID.global._Default._AllLogs` 替换为关联的数据集表路径：`PROJECT_ID.LINKED_DATASET_ID._AllLogs`。

## 将控制措施从试运行模式转换为正式强制执行

查看汇总报告，并解决合法 Agentic Workflows 中任何意外屏蔽的问题（例如，向 Agent Registry 添加缺失的目标主机名、更新 UAP CEL 条件或优化语义治理自然语言规则）。

确认试运行违规报告中仅显示未经授权或不安全的请求后，将每个控制措施转换为主动强制执行：

1. **Agent Gateway 上的 IAM UAP**：

  - **Google Cloud 控制台**：前往 **Agent Gateway** 页面，修改网关，然后在**访问权限授权**下选择**强制执行政策**（这会从扩展程序 `metadata` 中移除 `iamEnforcementMode`，从而启用主动强制执行）。
  - **gcloud CLI 或 Terraform**：在 IAP 授权扩展配置 (`iap-request-authz-extension.yaml`) 中，从 `metadata` 块中移除 `iamEnforcementMode: "DRY_RUN"`，然后重新导入扩展：

    ```
    gcloud service-extensions authz-extensions import EXTENSION_NAME \
        --source=iap-request-authz-extension.yaml \
        --location=LOCATION
    ```

2. **语义治理政策**：在语义治理授权扩展配置中，从 `metadata` 块中移除 `sgpEnforcementMode: "DRY_RUN"`（或设置 `sgpEnforcementMode: "ENFORCE"`），然后重新导入扩展。如需查看相关说明，请参阅[配置语义治理政策](configure-semantic-governance.md)。
3. **Model Armor 内容安全**：在 Model Armor 模板中，将 `template_metadata.enforcement_type` 从 `"INSPECT_ONLY"` 更新为 `"INSPECT_AND_BLOCK"`。如需了解相关说明，请参阅[在网关上配置 Model Armor](../configure-model-armor.md)。
4. **VPC Service Controls 服务边界**：按照[管理试运行配置](https://docs.cloud.google.com/vpc-service-controls/docs/manage-dry-run-configurations?hl=zh-cn#enforce-configuration)中的说明强制执行试运行边界配置。

## 后续步骤

- [通过 Agent Gateway 监控流量](../gateways/monitor-agent-gateway.md)
- [创建 IAM UAP](configure-iam-policies-uap.md)
- [监控语义治理政策](monitor-semantic-governance.md)
- [监控内容安全](../monitor-content-security.md)
- [排查 IAM UAP 问题](../../troubleshooting/troubleshoot-iam-policies-uap.md)
