---
title: "配置质量提醒"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/quality-alerts?hl=zh-cn
---

当代理的性能低于定义的阈值时，质量提醒会通知您。您可以使用这些提醒来检测**质量漂移**，即智能体性能随时间推移而明显下降。即使底层模型保持不变，也可能会出现这种下降，这通常是由现实世界用户行为的变化、不断演变的数据模式或复杂提示词链中的细微交互所驱动。

> **为何要使用质量提醒？**
>
>
> - **自动检测**：无需手动抽查即可识别性能下降。
> - **主动响应**：通过 Slack、电子邮件或 Pub/Sub 接收通知。
> - **可追溯性**：将提醒政策直接关联到导致偏移的具体跟踪记录。

配置**在线监控器**后，系统会自动将数字评估分数导出到 Cloud Monitoring。这些指标会在 Cloud Monitoring 中触发**突发事件**。然后，您可以创建**提醒政策**，以便在出现质量问题时通知您的团队。

您可以为特定监控器创建有针对性的提醒政策：

1. 在 Google Cloud 控制台中，前往 **Agent Platform > 智能体**页面。
2. 在左侧导航菜单中，选择**评估**。

   [前往“评估”](https://console.cloud.google.com/agent-platform/agent-evaluation?hl=zh-cn)
3. 选择**在线监控**标签页。点击监控器的**更多选项**
   *more_vert*，然后选择**创建提醒政策**。
4. 查看可用于该监控器的**提醒政策模板**。
5. 选择要启用的模板。系统会为监控器上配置的每个指标提供一个模板。
6. **配置通知**：选择**通知渠道**。如果您取消选中**使用通知渠道**，系统会执行检查，但不会主动通知用户。您仍然可以在 **Monitoring > 提醒**页面上查看触发的突发事件。
7. 点击**创建**。

## 通过信息中心创建建议的提醒

评估信息中心提供了一个快捷方式，可为所有活跃监控器启用广泛的质量护栏：

1. 在 Google Cloud 控制台中，前往 **Agent Platform > 智能体**页面。
2. 在左侧导航菜单中，选择**部署**，然后选择您的智能体。

   [转到部署](https://console.cloud.google.com/agent-platform/runtimes?hl=zh-cn)
3. 选择**信息中心**标签页，然后选择**评估**子部分。
4. 点击右上角的**推荐的提醒**按钮。
5. 查看可用模板，例如：

  - **在线监控器 - 评估得分较低**：如果监控器的汇总得分过低，则会触发。
  - **单项指标提醒**：针对**任务成功率**或**工具使用质量**等指标设置的具体阈值。

6. 选择模板和通知渠道，然后点击**创建**。

## 以编程方式创建提醒

对于大规模部署，您可以使用 `gcloud` CLI 或 Cloud Monitoring API 配置质量提醒。

### 使用 gcloud

通过 JSON 或 YAML 配置文件创建提醒政策：

```bash
gcloud monitoring policies create --policy-from-file="policy.yaml"
```

以下是一个 `policy.yaml` 示例，如果平均**任务成功**分数在 30 分钟的时间范围内低于 80%，则会触发该提醒：

```yaml
displayName: "Low Task Success Score"
conditions:
- displayName: "Task Success < 0.8"
  conditionThreshold:
    filter: >
      metric.type="aiplatform.googleapis.com/online_evaluator/scores"
      AND metric.labels.evaluation_metric_name="task_success"
    comparison: COMPARISON_LT
    thresholdValue: 0.8
    duration: 1800s
    aggregations:
    - alignmentPeriod: 60s
      perSeriesAligner: ALIGN_MEAN
combiner: OR
enabled: true
notificationChannels:
- "projects/YOUR_PROJECT_ID/notificationChannels/CHANNEL_ID"
```

### 使用 Agent Platform SDK

```python
from google.cloud import monitoring_v3

client = monitoring_v3.AlertPolicyServiceClient()
project_name = f"projects/YOUR_PROJECT_ID"

policy = {
    "display_name": "Agent Quality Drift",
    "conditions": [{
        "display_name": "Low Evaluation Score",
        "condition_threshold": {
            "filter": (
                'metric.type="aiplatform.googleapis.com/online_evaluator/scores"'
            ),
            "comparison": monitoring_v3.ComparisonType.COMPARISON_LT,
            "threshold_value": 0.7,
            "duration": {"seconds": 3600},
            "aggregations": [{
                "alignment_period": {"seconds": 60},
                "per_series_aligner": monitoring_v3.Aggregation.Aligner.ALIGN_MEAN,
            }],
        },
    }],
    "combiner": monitoring_v3.AlertPolicy.ConditionCombinerType.OR,
    "enabled": True,
}

response = client.create_alert_policy(name=project_name, alert_policy=policy)
print(f"Created alerting policy {response.name}")
```

## 管理提醒政策

使用 **Cloud Monitoring** 控制台查看提醒政策所在的位置并优化其配置。每个突发事件都包含关联的在线监控器的标签，可帮助您调查根本原因。

[转到提醒](https://console.cloud.google.com/monitoring/alerting?hl=zh-cn)
