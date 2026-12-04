---
title: "查看 Vertex AI Inference端点信息中心和端点指标"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/view-endpoint-metrics?hl=zh-cn
---

本页介绍了如何查看与 Vertex AI Inference 端点关联的
[Cloud Monitoring](https://docs.cloud.google.com/monitoring/docs/monitoring-overview?hl=zh-cn) 信息中心，以及如何
使用 [Metrics Explorer](https://docs.cloud.google.com/monitoring/charts/metrics-explorer?hl=zh-cn) 探索
端点指标数据。

如需了解 Gemini Enterprise Agent Platform 指标的说明，请参阅`aiplatform`指标中的
[Google Cloud](https://docs.cloud.google.com/monitoring/api/metrics_gcp_a_b?hl=zh-cn#gcp-aiplatform)。

## 查看预定义的 Gemini Enterprise Agent Platform 端点概览信息中心

如需查看 Vertex AI Inference 端点的预定义信息中心，请执行以下操作：

1. 前往**信息中心** 页面。 Google Cloud

   [转到“信息中心”](https://console.cloud.google.com/monitoring/dashboards?hl=zh-cn)

   如果您使用搜索栏查找此页面，请选择子标题为**监控**的结果。
2. 在控制台的工具栏中，选择您的项目。 Google Cloud Google Cloud
3. 在信息中心列表中，选择 **Gemini Enterprise Agent Platform 端点概览** 信息中心。

## 在 Metrics Explorer 中查看端点指标

如需在 Metrics Explorer 中查看端点的指标，请执行以下操作：

1. 前往 Google Cloud 控制台中的 **Metrics Explorer** 页面。

   [转到 Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer?hl=zh-cn)
2. 在**选择一个指标** 下，选择 **Gemini Enterprise Agent Platform 端点** 。
3. 在**活跃指标类别** 下，选择**基于日志的指标**
   或**预测**。
4. 在**活跃指标**下，选择所需的指标。
5. 点击**应用**。

## 后续步骤

- 了解如何[查看和自定义 Google Cloud 信息中心](https://docs.cloud.google.com/monitoring/charts/predefined-dashboards?hl=zh-cn)。
- 了解如何[创建和管理自定义信息中心](https://docs.cloud.google.com/monitoring/charts/dashboards?hl=zh-cn)。
- 详细了解 [Metrics Explorer](https://docs.cloud.google.com/monitoring/charts/metrics-selector?hl=zh-cn)。
- 详细了解[基于日志的指标](https://docs.cloud.google.com/stackdriver/docs/solutions/slo-monitoring/sli-metrics/logs-based-metrics?hl=zh-cn)。
