---
title: "查看 Vertex AI TensorBoard 数据"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-view?hl=zh-cn
---

Vertex AI TensorBoard Web 应用可直观呈现与 Vertex AI TensorBoard 实验相关的日志。此 Web 应用提供了多种工具和信息中心，用于直观呈现和比较各个实验运行的数据，以及[分析模型训练效果](../training/tensorboard-profiler.md)。

```text only
Note: If you are having trouble viewing results, make sure your user account
has the [Agent Platform Viewer](/gemini-enterprise-agent-platform/machine-learning/general/access-control#aiplatform.viewer) (or higher) role associated with it.
```

![TensorBoard 视图显示](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/tb-view-appears.png?hl=zh-cn)

如需详细了解每个信息中心，请参阅“可视化”的[自述文件](https://github.com/tensorflow/tensorboard/blob/master/README.md#the-visualizations)。

## 访问 Vertex AI TensorBoard Web 应用

使用以下地址格式可访问 Vertex AI TensorBoard Web 应用：

`https://REGION.tensorboard.googleusercontent.com/experiment/projects+PROJECT_NAME_OR_ID+locations+REGION+tensorboards+TENSORBOARD_ID+experiments+EXPERIMENT_NAME`

- `REGION`：TensorBoard 所在的区域
- `PROJECT_ID`：创建 TensorBoard 时所在的项目
- `TENSORBOARD_ID`：[TensorBoard ID](tensorboard-setup.md#tensorboard_id)
- `EXPERIMENT_NAME`：TensorBoard 实验的名称

任何有权限的用户都可以分享和使用此链接。

您可以通过插入相应值或通过以下方式访问链接，直接进入此处。

### gcloud CLI 和 Agent Platform SDK for Python

创建日志或将日志上传到 Vertex AI TensorBoard 时，gcloud CLI 和 SDK 会输出 Vertex AI TensorBoard 实例的链接。

### Google Cloud 控制台

您可以使用 Google Cloud 控制台访问 TensorBoard Web 应用。

### 实验

如果您的 Vertex AI TensorBoard 与 Gemini Enterprise Agent Platform 实验相关联（使用[默认实例](tensorboard-setup.md#use_default_instance)时会自动关联），您可以直接从“实验”页面访问 TensorBoard Web 应用。

![TensorBoard 视图](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/experiments-tb-view.png?hl=zh-cn)

### 自定义训练

如果您将 Vertex AI TensorBoard 与[自定义训练](tensorboard-training.md)搭配使用，则可以直接通过自定义训练作业访问 TensorBoard Web 应用。

1. 在 Google Cloud 控制台的 Gemini Enterprise Agent Platform 部分中，前往**训练**页面。[前往“训练”](https://console.cloud.google.com/agent-platform/training?hl=zh-cn)
2. 点击**自定义作业**标签页。
3. 从训练运行列表中选择您的训练作业。此时出现详细信息页面
4. 点击**打开 TensorBoard** 按钮。

   ![“打开 TensorBoard”按钮](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/custom-job-link.png?hl=zh-cn)

### Gemini Enterprise Agent Platform 流水线

如果您将 Vertex AI TensorBoard 与 [Agent Platform Pipelines](tensorboard-with-pipelines.md) 搭配使用，则可以直接从组件信息显示屏访问 TensorBoard Web 应用。

1. 在 Google Cloud 控制台的 Gemini Enterprise Agent Platform 部分中，前往**流水线**页面。[打开“流水线”](https://console.cloud.google.com/agent-platform/pipelines?hl=zh-cn)
2. 在“流水线”标签页中，滚动或过滤流水线列表以查找您的流水线。
3. 在流水线显示屏上，选择捕获 TensorBoard 指标时所在的组件（通常是训练组件）。
4. 选择右上角的**打开 TensorBoard** 按钮。

   ![分类的 TensorBoard 视图](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/image-classification-pipeline.png?hl=zh-cn)

## 在 Google Cloud 控制台中直观呈现 Vertex AI TensorBoard 指标

如果您的 TensorBoard 实例与 Vertex AI Experiments 关联（使用[默认 TensorBoard 实例](tensorboard-setup.md#use_default_instance)时自动执行），某些指标可以直接在 Google Cloud 控制台中直观呈现，而无需使用 Web 应用。

[比较和分析运行作业](compare-analyze-runs.md#console-compare-analyze-runs)文档介绍了如何查看实验运行作业的详细信息，以及如何在 Google Cloud 控制台中比较各个实验运行作业。TensorBoard 时序指标显示在 Gemini Enterprise Agent Platform Experiments 控制台导航栏的**图表**标签页下。

![具有时间序列数据图表的 Agent Platform 导航栏](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/compare-runs-single-run-details.png?hl=zh-cn)
