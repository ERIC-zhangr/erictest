---
title: "监控内容安全"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/monitor-content-security?hl=zh-cn
---

> **预览版
>
>  - Model Armor 数据洞见**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

本文档介绍了如何查看 [Model Armor](https://docs.cloud.google.com/model-armor/overview?hl=zh-cn) 为[受支持的 AI 智能体](../index.md#supported-agents)提供的内容安全数据洞见。

Model Armor 会对请求和回答进行筛选，以防范各类安全风险，例如间接提示词注入攻击、敏感数据泄露以及有害内容的生成或提供。如需了解详情，请参阅 [Model Armor](https://docs.cloud.google.com/model-armor/overview?hl=zh-cn)。

您可以在以下级别查看 Model Armor 操作的结果：

- [顶层视图](../index.md#view-security-insights-all-agents)：项目中所有受支持 AI 智能体的分析洞见
- [智能体级视图](../index.md#view-security-insights-single-agent)：单个 AI 智能体的数据洞见

## 准备工作

1. 在项目中的[一个或多个网关上配置 Model Armor](configure-model-armor.md)。
2. 如需监控与 Google Cloud MCP 服务器通信的智能体，请[为 MCP 服务器配置 Model Armor](https://docs.cloud.google.com/model-armor/model-armor-mcp-google-cloud-integration?hl=zh-cn)。
3. 为代理[设置跟踪](../scale/runtime/tracing.md)。

### 所需的角色

如需获得监控内容安全违规行为所需的权限，请让管理员向您授予项目的以下 IAM 角色：

- [Observability View Accessor](https://docs.cloud.google.com/iam/docs/roles-permissions/observability?hl=zh-cn#observability.viewAccessor) (`roles/observability.viewAccessor`)
- [Observability Analytics User](https://docs.cloud.google.com/iam/docs/roles-permissions/observability?hl=zh-cn#observability.analyticsUser) (`roles/observability.analyticsUser`)
- [Logs Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/logging?hl=zh-cn#logging.viewer) (`roles/logging.viewer`)
- [Logs View Accessor](https://docs.cloud.google.com/iam/docs/roles-permissions/logging?hl=zh-cn#logging.viewAccessor) (`roles/logging.viewAccessor`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

这些预定义角色包含监控内容安全违规行为所需的权限。如需查看所需的确切权限，请展开**所需权限**部分：

#### 所需权限

如需监控内容安全违规行为，您需要具备以下权限：

- `monitoring.monitoredResourceDescriptors.list`
- `monitoring.metricDescriptors.list`

您也可以使用[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取这些权限。

### 支持的智能体

**安全性**标签页中仅会填充以下智能体的 Model Armor 数据洞见：

- 在 Agent Runtime 中部署并由[配置了 Model Armor 的网关](configure-model-armor.md)管理的智能体。
- 部署在 Agent Runtime 中并[与Google Cloud MCP 服务器通信](https://docs.cloud.google.com/model-armor/model-armor-mcp-google-cloud-integration?hl=zh-cn)的智能体。
- 在[配置了 Model Armor 下限设置](https://docs.cloud.google.com/model-armor/configure-floor-settings?hl=zh-cn#configure-floor-settings)的项目中，部署在 Agent Runtime 中的智能体。

## 查看项目中受支持 AI 智能体的内容数据分析（顶层视图）

如需查看项目中所有受支持 AI 智能体的内容安全数据洞见，请按照以下步骤操作：

1. 在 Google Cloud 控制台中，前往 Gemini Enterprise Agent Platform 的**安全**标签页。

   [前往“安全性”](https://console.cloud.google.com/projectselector2/agent-platform/security?supportedpurview=project&hl=zh-cn)
2. 选择您的项目。

如果您在**安全**标签页中没有看到内容安全数据分析，并且您的项目中有[受支持的 AI 智能体](../index.md#supported-agents)，请[确保您已为智能体设置跟踪](../scale/runtime/tracing.md)。

## 查看 AI 智能体的内容数据分析（智能体级视图）

如需查看受支持代理的内容安全数据分析，请按以下步骤操作：

1. 在 Google Cloud 控制台中，前往 Agent Registry。

   [前往 Agent Registry](https://console.cloud.google.com/projectselector2/agent-platform/agent-registry?supportedpurview=project&hl=zh-cn)
2. 选择您的项目。
3. 点击代理的名称。
4. 点击**安全**标签。

## 查看被标记或屏蔽的互动次数

前往[顶级](monitor-content-security.md#view-security-insights-all-agents)或[代理级](monitor-content-security.md#view-security-insights-single-agent)**安全**标签页。

在**安全**标签页中，查看互动次数，包括被标记和被屏蔽的互动。**安全**标签页会显示以下指标：

- **总互动次数**：Model Armor 分析的提示和回答总数。
- **标记的互动次数**：违反 Model Armor 模板或下限设置中配置的政策的互动次数。
- **被阻止的互动次数**：如果您在 [`INSPECT_AND_BLOCK`](https://docs.cloud.google.com/model-armor/manage-templates?hl=zh-cn#templates-metadata) 模式下配置了 Model Armor，则此指标表示被阻止的互动次数。这些被屏蔽的互动违反了下限设置或模板。

> **注意：**如果 Model Armor 配置为 `INSPECT_ONLY` 模式，系统会记录违规行为，但请求会继续发送到模型。在此模式下，您可以检查 Model Armor 可能会采取哪些操作，并且由于请求未被屏蔽，您还可以检查模型是否独立拒绝了请求。检查 Cloud Logging 中的 `SanitizeOperationLogEntry` 记录，而不仅仅是响应正文。

## 监控内容安全违规行为

前往[顶级](monitor-content-security.md#view-security-insights-all-agents)或[代理级](monitor-content-security.md#view-security-insights-single-agent)**安全**标签页。

在**一段时间内的违规行为**图表中，监控一段时间内检测到的违规行为数量。

检测到的违规行为分为以下几类：

- **提示注入和越狱**：内容违规，表明存在包含恶意命令或越狱尝试的提示。如需了解详情，请参阅[提示词注入和越狱检测](https://docs.cloud.google.com/model-armor/overview?hl=zh-cn#ma-prompt-injection)。
- **恶意网址**：内容违规，表明存在恶意网址。如需了解详情，请参阅[恶意网址检测](https://docs.cloud.google.com/model-armor/overview?hl=zh-cn#ma-malicious-url-detection)。
- **Responsible AI**：安全过滤器检测到的内容违规行为，例如骚扰和仇恨言论。如需查看 Responsible AI 类别的完整列表，请参阅 [Responsible AI 安全过滤条件](https://docs.cloud.google.com/model-armor/overview?hl=zh-cn#ma-responsible-ai-safety-categories)。
- **敏感数据**：涉及您定义的[敏感信息类型](https://docs.cloud.google.com/sensitive-data-protection/docs/infotypes-reference?hl=zh-cn)或[自定义信息类型](https://docs.cloud.google.com/sensitive-data-protection/docs/creating-custom-infotypes?hl=zh-cn)的内容违规行为。如需了解详情，请参阅 [Sensitive Data Protection](https://docs.cloud.google.com/model-armor/overview?hl=zh-cn#ma-sensitive-data-protection)。

  > **注意：**敏感数据内容违规次数会计入总违规次数，但不会显示在单独的类别中。

如需详细了解这些检测器，请参阅 [Model Armor 过滤条件](https://docs.cloud.google.com/model-armor/overview?hl=zh-cn#ma-filters)。

## 找出违规次数最多的客服人员

前往[顶层](monitor-content-security.md#view-security-insights-all-agents)**安全**标签页。

**Security**（安全）标签页会显示违规次数最多的前 10 个智能体。该列表会显示每个代理的代理 ID 以及为该代理检测到的违规行为数量。

如需查看列表中特定智能体的 Model Armor 数据洞见，请前往智能体注册表，按智能体 ID 搜索该智能体。然后，前往该代理的[代理级](monitor-content-security.md#view-security-insights-single-agent)**安全**标签页。

[前往 Agent Registry](https://console.cloud.google.com/projectselector2/agent-platform/agent-registry?supportedpurview=project&hl=zh-cn)

## 使用 SQL 查询和分析遥测数据

如需查询和分析 Model Armor 中的遥测数据，请使用 Observability Analytics，它提供基于 SQL 的查询接口。

1. 前往[顶层](monitor-content-security.md#view-security-insights-all-agents)**安全**标签页。
2. 对于要查询的视图，点击 more_vert **更多图表选项 > 在 Observability Analytics 中探索**。

如需了解如何使用 Observability Analytics 的一般说明，请参阅[使用 Observability Analytics 查询和分析遥测数据](https://docs.cloud.google.com/stackdriver/docs/observability/analytics?hl=zh-cn)。

## 将违规数据下载到 PNG 或 CSV 文件

如需将违规数据下载为 PNG 或 CSV 文件，请按照以下步骤操作：

1. 在**安全**标签页上的**违规行为随时间的变化**视图中，选择要下载数据的时间段。
2. 依次点击 more_vert **更多图表选项 > 下载**。
3. 点击**下载 PNG** 或**下载 CSV**，以您偏好的格式下载数据。

## 在 Logs Explorer 中查看非结构化安全日志条目

如需在 **Logs Explorer** 中查询原始文本安全日志条目，您可以使用 `logName` 字段搜索 Model Armor 清理内容结果。

如需查询这些日志，请完成以下步骤：

1. 在 Google Cloud 控制台中，前往 **Logs Explorer** 页面。

   [转到日志浏览器](https://console.cloud.google.com/logs?hl=zh-cn)
2. 点击**显示查询**切换开关。
3. 将以下内容粘贴到查询字段中：

   ```
   logName="projects/PROJECT_ID/logs/modelarmor.googleapis.com%2Fsanitize_operations"
   ```

   请将 `PROJECT_ID` 替换为您的 Google Cloud 项目 ID。
4. 点击**运行查询**。

如需详细了解日志记录过滤条件和新鲜度窗口如何影响结果，请参阅网关监控页面上的[日志新鲜度警告](gateways/monitor-agent-gateway.md#log-names)。

## 后续步骤

        指南

### [Model Armor 审计日志记录](https://docs.cloud.google.com/model-armor/audit-logging-model-armor?hl=zh-cn)

了解 Model Armor 的审核日志记录。

        指南

### [为 Model Armor 配置日志记录](https://docs.cloud.google.com/model-armor/configure-logging?hl=zh-cn)

了解如何为 Model Armor 配置日志记录。

        问题排查

### [排查 Model Armor 问题](https://docs.cloud.google.com/model-armor/troubleshooting?hl=zh-cn)

了解如何排查 Model Armor 问题。
