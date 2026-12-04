---
title: "使用信息中心监控弹性事件"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/monitor-resilience-dashboard?hl=zh-cn
---

如果您对 Gemini Enterprise Agent Platform 训练集群感兴趣，请与您的销售代表联系以获取访问权限。

训练集群会对节点运行[自动化健康检查](cluster-resiliency.md#auto-health-recovery)，并在检查失败时进行干预。例如，在识别出致命 XID 错误后，它可能会排空节点、重新将受影响的 Slurm 作业加入队列，并重新创建节点。其中每项干预措施都会作为*弹性事件*写入项目的日志中。

本页面介绍了如何构建自定义 [Cloud Monitoring 信息中心](https://docs.cloud.google.com/monitoring/charts/dashboards?hl=zh-cn)，以便在计算节点的 Slurm 状态旁边绘制这些弹性事件，从而查看服务采取了哪些恢复操作，以及这些操作与集群状态之间的关联。该信息中心包含两个图表：

- **Slurm 节点状态**：一段时间内处于每个 Slurm 状态的节点数，取自 `hypercomputecluster.googleapis.com/slurm/node_state` 指标。
- **弹性事件**：弹性事件的数量，按事件类型细分，取自您在下一部分中创建的基于日志的指标。

![一个包含两个图表的信息中心：一个图表显示每个 Slurm 状态下的节点随时间的变化情况，另一个图表是堆叠条形图，按事件类型统计弹性事件。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/training-clusters-resilience-dashboard.png?hl=zh-cn)

**图 1.** 将这两个图表结合起来看，可以了解恢复操作的效果：当服务替换未通过 prolog 健康检查的节点时，空闲节点数量会下降，而导致这种情况的事件会显示在下方。

## 准备工作

安装并初始化 Google Cloud CLI，然后设置包含训练集群的项目：

```bash
gcloud auth login
gcloud config set project PROJECT_ID
```

将 `PROJECT_ID` 替换为您的项目 ID。

### 所需的角色

如需获得创建基于日志的指标和信息中心所需的权限，请让管理员为您授予项目的以下 IAM 角色：

- 创建基于日志的指标：[Logs Configuration Writer](https://docs.cloud.google.com/iam/docs/roles-permissions/logging?hl=zh-cn#logging.configWriter) (`roles/logging.configWriter`)
- 创建信息中心：[Monitoring Dashboard Configuration Editor](https://docs.cloud.google.com/iam/docs/roles-permissions/monitoring?hl=zh-cn#monitoring.dashboardEditor) (`roles/monitoring.dashboardEditor`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

这些预定义角色包含创建基于日志的指标和信息中心所需的权限。如需查看所需的确切权限，请展开**所需权限**部分：

#### 所需权限

您需要具备以下权限才能创建基于日志的指标和信息中心：

- 创建基于日志的指标：
                    `logging.logMetrics.create`
- 创建信息中心：
                    `monitoring.dashboards.create`

您也可以使用[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取这些权限。

## 创建基于日志的指标

弹性事件会记录在项目的日志中，其中每个事件都带有以 `RESILIENCE_EVENT_TYPE_` 为前缀的 `event_type` 标签。如需在 Logs Explorer 中查看原始事件，请使用以下查询：

```carbon
labels.event_type=~"RESILIENCE_EVENT_TYPE_.*"
```

Cloud Monitoring 无法直接绘制日志条目图表，因此您首先需要将此查询转换为[基于日志的指标](https://docs.cloud.google.com/logging/docs/logs-based-metrics?hl=zh-cn)。

1. 将以下配置保存到名为 `resilience_metric.yaml` 的文件中：

   ```carbon
   name: training_cluster_resilience_events
   description: "Resilience events on training cluster nodes (VM instances)."
   filter: 'resource.type="gce_instance" AND labels.event_type=~"RESILIENCE_EVENT_TYPE_.*"'
   metricDescriptor:
     metricKind: DELTA
     valueType: INT64
     unit: "1"
     labels:
       - key: cluster_id
         valueType: STRING
         description: "The ID of the training cluster."
       - key: event_type
         valueType: STRING
         description: "The type of resilience event."
       - key: slurm_job_name
         valueType: STRING
         description: "The name of the Slurm job that triggered the resilience event, if applicable."
       - key: slurm_job_id
         valueType: STRING
         description: "The ID of the Slurm job that triggered the resilience event, if applicable."
       - key: slurm_job_partition
         valueType: STRING
         description: "The partition that the resilience event acts on."
   labelExtractors:
     cluster_id: "EXTRACT(labels.cluster_id)"
     event_type: "EXTRACT(labels.event_type)"
     slurm_job_name: "EXTRACT(labels.slurm_job_name)"
     slurm_job_id: "EXTRACT(labels.slurm_job_id)"
     slurm_job_partition: "EXTRACT(labels.slurm_job_partition)"
   ```

   `labelExtractors` 字段会将每个日志条目的标签复制到指标中，以便您按事件类型、集群或 Slurm 作业细分图表。
2. 创建指标：

   ```scdoc
   gcloud logging metrics create training_cluster_resilience_events \
       --config-from-file=resilience_metric.yaml
   ```
3. 验证指标是否存在：

   ```scdoc
   gcloud logging metrics describe training_cluster_resilience_events
   ```

   您还可以在 Google Cloud 控制台中的[**基于日志的指标**](https://console.cloud.google.com/logs/metrics?hl=zh-cn)页面上确认该指标。

## 创建信息中心

1. 将以下配置保存到名为 `resilience_dashboard.json` 的文件中：

   ```carbon
   {
     "displayName": "Training Clusters Resilience Dashboard",
     "mosaicLayout": {
       "columns": 48,
       "tiles": [
         {
           "height": 16,
           "width": 24,
           "widget": {
             "title": "Slurm node states",
             "xyChart": {
               "chartOptions": {
                 "mode": "COLOR"
               },
               "dataSets": [
                 {
                   "minAlignmentPeriod": "60s",
                   "plotType": "LINE",
                   "targetAxis": "Y1",
                   "timeSeriesQuery": {
                     "timeSeriesFilter": {
                       "aggregation": {
                         "alignmentPeriod": "60s",
                         "crossSeriesReducer": "REDUCE_SUM",
                         "groupByFields": [
                           "metric.label.\"state\""
                         ],
                         "perSeriesAligner": "ALIGN_MEAN"
                       },
                       "filter": "metric.type=\"hypercomputecluster.googleapis.com/slurm/node_state\" resource.type=\"gce_instance\""
                     }
                   }
                 }
               ],
               "yAxis": {
                 "scale": "LINEAR"
               }
             }
           }
         },
         {
           "yPos": 16,
           "height": 16,
           "width": 24,
           "widget": {
             "title": "Resilience events",
             "xyChart": {
               "chartOptions": {
                 "mode": "COLOR"
               },
               "dataSets": [
                 {
                   "minAlignmentPeriod": "60s",
                   "plotType": "STACKED_BAR",
                   "targetAxis": "Y1",
                   "timeSeriesQuery": {
                     "timeSeriesFilter": {
                       "aggregation": {
                         "alignmentPeriod": "60s",
                         "crossSeriesReducer": "REDUCE_COUNT",
                         "groupByFields": [
                           "metric.label.\"event_type\""
                         ],
                         "perSeriesAligner": "ALIGN_COUNT"
                       },
                       "filter": "metric.type=\"logging.googleapis.com/user/training_cluster_resilience_events\" resource.type=\"gce_instance\""
                     }
                   }
                 }
               ],
               "yAxis": {
                 "scale": "LINEAR"
               }
             }
           }
         }
       ]
     }
   }
   ```

   如果您在上一部分中为基于日志的指标指定了其他名称，请更改 `logging.googleapis.com/user/` 过滤条件以匹配该名称。
2. 创建信息中心：

   ```scdoc
   gcloud monitoring dashboards create \
       --config-from-file=resilience_dashboard.json
   ```
3. 在 Google Cloud 控制台中，前往[**信息中心**](https://console.cloud.google.com/monitoring/dashboards?hl=zh-cn)页面，然后在**我的信息中心**下，打开**训练集群弹性信息中心**。信息中心可能需要大约一分钟才会显示。

## 问题排查

以下部分介绍了您在创建指标和信息中心后最可能遇到的问题。

### “弹性事件”图表为空

基于日志的指标不会回填。它仅统计在您创建指标*之后*到达的日志条目。如[基于日志的指标概览](https://docs.cloud.google.com/logging/docs/logs-based-metrics?hl=zh-cn#metric-types)中所述，指标不会以追溯方式填充来自 Cloud Logging 中已有日志条目的数据。

如果自您创建指标以来发生了弹性事件，但图表仍然为空，请运行[创建基于日志的指标](../../../index.md#create-metric)中的查询，确认 Logs Explorer 中是否存在这些事件。

### “Slurm 节点状态”图表缺少部分集群

`hypercomputecluster.googleapis.com/slurm/node_state` 指标仅由运行足够新版本的集群软件的集群报告。如果图表中缺少某个集群，请[更新该集群](manage-cluster.md)，然后再次查看图表。

### “Slurm 节点状态”图表不显示登录节点

这是正常现象。登录节点没有 Slurm 状态（例如 `idle` 或 `mixed`），因此不会报告 `slurm/node_state` 指标。

### “弹性事件”图表中的事件数量偏高

Cloud Logging 会至少处理每个日志条目一次，因此暂时性内部错误可能会导致条目被多次统计。如需了解详情，请参阅[排查基于日志的指标问题](https://docs.cloud.google.com/logging/docs/logs-based-metrics/troubleshooting?hl=zh-cn)。

日志条目本身就是可信来源。如需获取某个时间范围内的确切计数，请在 Logs Explorer 中查询事件，而不是从图表中读取事件。

## 后续步骤

- [了解集群弹性机制的工作原理](cluster-resiliency.md)
- [查看集群的预构建可观测性信息中心](view-clusters.md#describe)
- [监控 Gemini Enterprise Agent Platform 上的训练作业](../../general/monitoring-metrics.md)
