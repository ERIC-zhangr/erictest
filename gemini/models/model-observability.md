---
title: "监控模型"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-observability?hl=zh-cn
---

本文档介绍了如何在 Gemini Enterprise Agent Platform 中监控全托管式模型的行为、健康状况和性能。其中介绍了如何使用预构建的模型可观测性信息中心来深入了解模型使用情况、识别延迟问题并排查错误。

您将了解如何实现完成以下任务：

- 访问和解读模型可观测性信息中心。
- 查看可用的监控指标。
- 使用 Metrics Explorer 监控模型端点流量。

## 访问和解读模型可观测性信息中心

Agent Platform 提供了一个预构建的模型可观测性信息中心，用于查看全托管式模型的行为、健康状况和性能。全托管式模型（也称为模型即服务 [MaaS]）由 Google 提供，包括 Google 的 Gemini 模型和具有托管端点的合作伙伴模型。信息中心不包含来自自托管模型的指标。

智能体平台会自动收集并报告 MaaS 模型的活动，以帮助您快速排查延迟问题并监控容量。

![Cloud Console 中的示例模型可观测性信息中心](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/observability-dashboard.png?hl=zh-cn)

模型可观测性信息中心示例

### 使用场景

作为应用开发者，您可以查看用户如何与您公开的模型进行互动。例如，您可以查看模型用量（每秒模型请求数）和用户提示的计算强度（模型调用延迟时间）随时间的趋势。因此，由于这些指标与模型用量相关，您还可以估算运行每个模型的费用。

出现问题时，您可以通过信息中心快速排查问题。您可以通过查看 API 错误率、第一个 token 延迟时间和 token 吞吐量，检查模型是否可靠且及时地进行回答。

### 可用的监控指标

模型可观测性信息中心会显示 Cloud Monitoring 收集的部分指标，例如每秒模型请求数 (QPS)、token 吞吐量和第一个 token 延迟时间。[查看信息中心](../index.md#view)，查看所有可用指标。

### 限制

Agent Platform 仅会针对对模型端点的 API 调用捕获信息中心指标。 Google Cloud 控制台使用情况（例如 Agent Studio 中的指标）不会添加到信息中心。

### 查看信息中心

1. 在 Google Cloud 控制台的“智能体平台”部分，前往**概览**页面。

   [前往 Agent Platform](https://console.cloud.google.com/agent-platform/?hl=zh-cn)
2. 在**概览**页面上的**模型可观测性**下，点击**显示所有指标**，以便在 Google Cloud Observability 控制台中查看模型可观测性信息中心。

   > **注意：**只有当您或其他用户向项目中的 MaaS 模型发出 API 调用时，可观测性部分才会显示。
3. 如需查看特定模型或特定位置的指标，请在信息中心页面顶部设置一个或多个过滤条件。

   如需了解每个指标的说明，请参阅[Google Cloud 指标](https://docs.cloud.google.com/monitoring/api/metrics_gcp_a_b?hl=zh-cn#gcp-aiplatform)页面上的“`aiplatform`”部分。

### 查看 1 秒分辨率

启用推理请求元数据日志记录后，模型可观测性信息中心会向其现有图表添加 1 秒分辨率选项。1 秒选项会读取推理请求元数据日志，而不是 1 分钟汇总指标，因此它们会显示 1 分钟平均值隐藏的突发流量。

1 秒选项需要为项目启用推理请求元数据日志记录，并将 `_Default` 日志存储桶升级到 Observability Analytics。如需开启日志记录，请参阅[启用推理请求元数据日志](capabilities/inference-metadata-logging.md#enable)。

> **注意：**推理请求元数据日志记录涵盖 Gemini 和 Claude 模型，适用于预配吞吐量和日志支持的每个随用随付选项。需支付 Cloud Logging 费用。

如需查看这些指标，请点击**显示所有指标**以打开模型可观测性信息中心。支持 1 秒分辨率的图表在其标题中有一个下拉菜单：每秒模型请求数 (QPS)、按模型统计的 token 数量、按响应代码统计的模型调用次数、模型调用错误率 (%) 以及“Token”部分中的图表。每个下拉菜单都会保留现有的**指标中的 1 分钟分辨率**选项作为默认选项，并添加**日志中的 1 秒分辨率**选项。选择 1 秒选项并将时间范围设置为 200 秒或更短，即可看到每秒一个点；在较长的时间范围内，每个点都是其存储桶中每秒的平均值。在日志记录功能开启之前，1 秒选项会显示“此时间窗口内没有推理请求日志。Turn on logging to see 1-second data.”，而 1 分钟选项则照常运行。

![已选择“1 秒”分辨率选项的模型可观测性图表](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/model-observability-1-second-option.png?hl=zh-cn)

    一个模型可观测性图表，其下拉菜单设置为“1 秒分辨率（来自日志）”选项。

## 监控模型端点流量

请按照以下说明在 Metrics Explorer 中监控端点的流量。

1. 在 Google Cloud 控制台中，前往 **Metrics Explorer** 页面。

   [转到 Metrics Explorer](https://console.cloud.google.com/projectselector/monitoring/metrics-explorer?supportedpurview=project%2Cfolder%2CorganizationId&hl=zh-cn)
2. 选择要查看指标的项目。
3. 在**指标**下拉菜单中，点击**选择指标**。
4. 在**按资源或指标名称过滤**搜索栏中，输入 `Gemini Enterprise Agent Platform Endpoint`。
5. 选择 **Agent Platform 端点 > 预测**指标类别。在**活跃指标**下，选择以下任一指标：

   点击**应用**。如需添加多个指标，请点击**添加查询**。

   您可以使用以下下拉菜单过滤或汇总指标：

  - **`prediction/online/error_count`**
  - **`prediction/online/prediction_count`**
  - **`prediction/online/prediction_latencies`**
  - **`prediction/online/response_count`**

  - 如需根据指定条件选择和查看部分数据，请使用**过滤条件**下拉菜单。 例如，如需过滤模型 `gemini-2.0-flash-001`，请使用 `endpoint_id = gemini-2p0-flash-001`（请注意，模型版本中的 `.` 会替换为 `p`）。
  - 如需将多个数据点合并为单个值并查看指标的摘要视图，请使用**汇总**下拉菜单。 例如，您可以汇总`response_code`的**总和**。

6. （可选）您可以为端点设置提醒。如需了解详情，请参阅[管理提醒政策](https://docs.cloud.google.com/monitoring/alerts/manage-alerts?hl=zh-cn)。

如需查看您使用信息中心向项目添加的指标，请参阅[信息中心概览](https://docs.cloud.google.com/monitoring/dashboards?hl=zh-cn)。

## 后续步骤

- 如需分析单个请求（包括秒级突发和缓存命中率），请参阅[记录推理请求元数据](capabilities/inference-metadata-logging.md)。
- 如需了解如何为信息中心创建提醒，请参阅[提醒概览](https://docs.cloud.google.com/monitoring/alerts?hl=zh-cn)。
- 如需了解指标数据保留，请参阅 [Monitoring 配额和限制](https://docs.cloud.google.com/monitoring/quotas?hl=zh-cn#data_retention_policy)。
- 如需了解静态数据，请参阅[保护静态数据](https://docs.cloud.google.com/monitoring/compliance/data-at-rest?hl=zh-cn)。
- 如需查看 Cloud Monitoring 收集的所有指标的列表，请参阅[Google Cloud 指标](https://docs.cloud.google.com/monitoring/api/metrics_gcp_a_b?hl=zh-cn#gcp-aiplatform)页面上的“`aiplatform`”部分。
