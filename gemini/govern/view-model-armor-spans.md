---
title: "查看 Model Armor 轨迹 span"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/view-model-armor-spans?hl=zh-cn
---

> **预览版
>
>  - Model Armor 跟踪记录 span**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

本文档介绍了跟踪记录中的 Model Armor span 以及如何查看其详细信息。如需详细了解跟踪记录，请参阅[查看代理跟踪记录](../optimize/observability/traces.md)。

## 关于 Cloud Trace 和智能体可观测性

[*跟踪记录*](https://docs.cloud.google.com/trace/docs/traces-and-spans?hl=zh-cn)表示分布式应用中各部分请求的路径。也就是说，每个跟踪记录都代表一个端到端操作。由于跟踪记录由 span（单个函数或操作的记录）组成，因此您可以通过跟踪记录跟踪请求流并检查延迟时间数据。此信息可帮助您确定问题的根本原因。

Cloud Trace 是 Google Cloud的分布式跟踪系统，它提供了[探索跟踪记录](https://docs.cloud.google.com/trace/docs/finding-traces?hl=zh-cn)或[使用 SQL 分析跟踪记录数据](https://docs.cloud.google.com/trace/docs/analytics?hl=zh-cn)的功能。不过，许多Google Cloud 服务（例如[应用监控](https://docs.cloud.google.com/monitoring/docs/about-application-monitoring?hl=zh-cn)和代理注册表）都可以显示由 Cloud Trace 管理的数据。借助这些服务，您可以在所用服务的上下文中查看跟踪记录数据。

## 准备工作

1. 启用 Cloud Trace、Cloud Logging、Telemetry 和 Model Armor API（如果尚未启用）。

   **启用 API 所需的角色**

   如需启用 API，您需要拥有 `serviceusage.services.enable` 权限。如果您创建了项目，则可能已经通过 Owner 角色 (`roles/owner`) 拥有此权限。否则，您可以通过 Service Usage Admin 角色 (`roles/serviceusage.serviceUsageAdmin`) 获得此权限。[了解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

   [启用 API](https://console.cloud.google.com/apis/enableflow?apiid=cloudtrace.googleapis.com%2Clogging.googleapis.com%2Ctelemetry.googleapis.com%2Cmodelarmor.googleapis.com&hl=zh-cn)
2. 为代理[设置跟踪](../scale/runtime/tracing.md)。
3. [在网关上配置 Model Armor](configure-model-armor.md) 或在 [Google CloudMCP 服务器](https://docs.cloud.google.com/model-armor/model-armor-mcp-google-cloud-integration?hl=zh-cn)上配置 Model Armor。

### 所需的角色

如需获得查看跟踪记录数据所需的权限，请让管理员为您授予项目的以下 IAM 角色：

- [Cloud Trace User](https://docs.cloud.google.com/iam/docs/roles-permissions/cloudtrace?hl=zh-cn#cloudtrace.user) (`roles/cloudtrace.user`)
- [Logs Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/logging?hl=zh-cn#logging.viewer) (`roles/logging.viewer`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

如需了解您可能需要的其他角色，请参阅 [Cloud Trace 访问权限控制](https://docs.cloud.google.com/trace/docs/iam?hl=zh-cn)和 [Cloud Logging 访问权限控制](https://docs.cloud.google.com/logging/docs/access-control?hl=zh-cn)。

## 支持的载荷

如需查看支持的载荷列表，请参阅[支持和不支持的载荷](configure-model-armor.md#supported-unsupported-payloads)。

对于包含不受支持的载荷的请求，Model Armor 会生成一个包含错误的 span。

## Model Armor span 名称和属性

Model Armor 提供以下 span：

- 父 span：`apply_guardrail "Google Cloud Model Armor"`
- 子 span：`Request Path`
- 子 span：`Response Path`

以下部分列出了 Model Armor span 的所有可能属性。并非每个 span 都包含所有属性。
这些属性名称可能会发生变化。

### 父 span 属性

父 span `apply_guardrail "Google Cloud Model Armor"` 具有以下属性：

- `cloud.provider`：与操作关联的云服务商。
- `cloud.region`：发生操作的 Google Cloud 区域。
- `gcp.project_id`：发生操作的项目的 ID。
- `rpc.system`：用于操作的底层远程过程调用 (RPC) 框架或协议，例如 `grpc`。
- `service.name`：与操作关联的 Google Cloud 服务。
  对于 Model Armor span，此字段的值为 `modelarmor`。

### 请求路径属性

`Request Path` 子 span 具有以下属性：

- `gen_ai.security.target.type`：应用护栏的内容或操作类型。在 `Request Path` span 中，此值始终为 `input`。
- `gen_ai.security.decision.type`：Model Armor 应用的判定或操作。值 `modify` 表示 Model Armor 根据提供的模板从内容中隐去（*去标识化*）了敏感数据。
- `gen_ai.security.decision.code`：安全决策的数字代码。
- `gen_ai.security.decision.reason`：用户可读的决策原因。
- `gen_ai.security.policy.id`：Model Armor 模板的完整资源名称，格式为 `projects/PROJECT_ID/locations/LOCATION/templates/MODEL_ARMOR_TEMPLATE_ID`。
- `gen_ai.security.policy.name`：用于操作的 Model Armor 模板的名称。
- `gcp.modelarmor.filter.match.state`：内容是否违反了任何 [Model Armor 过滤器](https://docs.cloud.google.com/model-armor/overview?hl=zh-cn#ma-filters)（也称为*检测器*）。
- `gcp.modelarmor.violations`：内容违反的 Model Armor 过滤条件。值为 `deidentified` 表示 Model Armor 根据提供的模板从内容中隐去了敏感数据。
- `gcp.modelarmor.rai.violations`：内容违反的 Responsible AI 类别。如需了解详情，请参阅 [Responsible AI 安全性过滤机制](https://docs.cloud.google.com/model-armor/overview?hl=zh-cn#ma-responsible-ai-safety-categories)。
- `gcp.modelarmor.sdp.info_types`：由 Sensitive Data Protection 过滤条件识别的敏感数据类型（例如 `EMAIL_ADDRESS` 或 `PHONE_NUMBER`）。
- `error.type`：所遇错误的标识符。

### 响应路径属性

`Response Path` 子 span 具有以下属性：

- `gen_ai.security.target.type`：应用护栏的内容或操作类型。在 `Response Path` span 中，此值始终为 `output`。
- `gen_ai.security.decision.type`：Model Armor 应用的判定或操作。值 `modify` 表示 Model Armor 根据提供的模板从内容中隐去（*去标识化*）了敏感数据。
- `gen_ai.security.decision.code`：安全决策的数字代码。
- `gen_ai.security.decision.reason`：用户可读的决策原因。
- `gen_ai.security.policy.id`：Model Armor 模板的完整资源名称，格式为 `projects/PROJECT_ID/locations/LOCATION/templates/MODEL_ARMOR_TEMPLATE_ID`。
- `gen_ai.security.policy.name`：用于操作的 Model Armor 模板的名称。
- `gcp.modelarmor.filter.match.state`：内容是否违反了任何 [Model Armor 过滤器](https://docs.cloud.google.com/model-armor/overview?hl=zh-cn#ma-filters)（也称为*检测器*）。
- `gcp.modelarmor.violations`：内容违反的 Model Armor 过滤条件。值为 `deidentified` 表示 Model Armor 根据提供的模板从内容中隐去了敏感数据。
- `gcp.modelarmor.rai.violations`：内容违反的 Responsible AI 类别。如需了解详情，请参阅 [Responsible AI 安全性过滤机制](https://docs.cloud.google.com/model-armor/overview?hl=zh-cn#ma-responsible-ai-safety-categories)。
- `gcp.modelarmor.sdp.info_types`：由 Sensitive Data Protection 过滤条件识别的敏感数据类型（例如 `EMAIL_ADDRESS` 或 `PHONE_NUMBER`）。
- `error.type`：所遇错误的标识符。

## 查看 Model Armor span 的详细信息

如需查看 Model Armor span 及其详细信息（包括其属性和 DAG），请按以下步骤操作：

1. 在 Google Cloud 控制台中，前往“智能体注册表”。

   [前往 Agent Registry](https://console.cloud.google.com/projectselector2/agent-platform/agent-registry?supportedpurview=project&hl=zh-cn)
2. 选择您的项目。
3. 点击代理的名称。
4. 点击**跟踪记录**标签页。
5. 点击要查看的跟踪记录的 ID。如果跟踪记录涉及 Model Armor span，则跟踪记录会包含 `apply_guardrail "Google Cloud Model Armor"` span。
6. 探索跟踪记录：

  - 如需以有向无环图 (DAG) 的形式查看跟踪记录，请点击**图表**视图。此视图以节点链接图的形式表示智能体的执行轨迹。DAG 强调不同跟踪 span 之间的因果关系和依赖关系，并显示一个操作如何触发下一个操作。图中的每个节点都是一个 span。
  - 如需以时间轴形式查看跟踪记录，请点击**时间轴**视图。时间轴中的每个条形都代表一个 span。

7. 点击 span 可查看其属性。

或者，点击**在 Cloud Trace 中查看**，通过 **Trace 探索器**查看项目中的所有 span。[应用 span 过滤条件](https://docs.cloud.google.com/trace/docs/finding-traces?hl=zh-cn#apply-span-filters)以搜索 `apply_guardrail "Google Cloud Model Armor"` span。

## 后续步骤

- [为智能体设置跟踪](../scale/runtime/tracing.md)
- [在网关上配置 Model Armor](configure-model-armor.md)
- [监控内容安全](monitor-content-security.md)
- [查看智能体跟踪记录](../optimize/observability/traces.md)
