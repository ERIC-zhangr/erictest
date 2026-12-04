---
title: "管理模型监控"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/manage-model-monitors?hl=zh-cn
---

> **预览**
>
>
>
>
> 此产品或功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“正式发布前产品条款”的约束。
>
>  正式发布前产品和功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

本页面介绍如何更新和删除模型监控。

## 更新模型监控

可更新模型监控以修改监控作业的默认配置。您无法更改模型监控关联的模型版本。请改为创建新模型监控。

### 控制台

1. 在 Google Cloud 控制台中，前往 **Monitoring** 页面。

   [转到“监控”](https://console.cloud.google.com/agent-platform/model-monitoring/model-monitors?hl=zh-cn)
2. 点击模型监控以转到**监控详细信息**页面。
3. 点击**修改配置**以更新模型监控。
4. 修改架构、通知、训练数据源和目标。
5. 点击**保存**。

### Python SDK

您可以更新以下规范：

- 显示名称
- 训练数据集
- 模型架构
- 默认监控目标
- 默认监控输出规范
- 默认监控通知规范
- 特征归因的默认说明规范

以下示例会更新模型架构：

```python
monitor_2.update(model_monitoring_schema=MODEL_MONITORING_SCHEMA)
```

## 删除模型监控

移除模型监控以防止授权用户无意中对未使用的模型监控运行监控作业。当您删除模型监控时，所有关联监控数据都会被删除，但监控导出的指标和统计信息除外，这些内容仍保留在 Cloud Monitoring 和您的 Cloud Storage 中。

### 控制台

1. 在 Google Cloud 控制台中，前往 **Monitoring** 页面。

   [转到“监控”](https://console.cloud.google.com/agent-platform/model-monitoring/model-monitors?hl=zh-cn)
2. 点击模型监控以转到**监控详细信息**页面。
3. 点击**修改配置**以更新模型监控。

### Python SDK

```python
from google.cloud.aiplatform.private_preview.centralized_model_monitoring
import model_monitor

my_model_monitor.delete(force=true)
```
