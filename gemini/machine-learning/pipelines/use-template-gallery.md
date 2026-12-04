---
title: "使用模板库中的预构建模板"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/use-template-gallery?hl=zh-cn
---

Gemini Enterprise Agent Platform 流水线**模板库**中包含 Google 编写的流水线模板和组件，可用于创建流水线运行或嵌入自己的流水线中。

> **注意：****模板库**包含正式版 (GA) 流水线模板和组件以及预览版模板。如需了解每个模板的服务条款，请参阅相关文档。如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)。

![显示“模板库”页面，其中包含 Google 编写的用于表格工作流的流水线模板](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/pipelines/images/vertex-ai-pipelines-template-gallery.png?hl=zh-cn)

## 从模板库创建流水线运行

按照以下说明通过**模板库**中由 Google 编写的模板创建流水线运行。或者，您也可以创建自己的自定义流水线模板，然后基于该模板创建流水线运行。如需详细了解如何创建和使用自定义流水线模板，请参阅[创建、上传和使用流水线模板](create-pipeline-template.md)。

### 控制台

> **注意：**以下说明介绍了如何使用**创建流水线运行**页面的默认界面创建流水线运行，该界面包含**运行详情**和**运行时配置**部分。对于**模板库**中的部分模板，此页面包含额外的部分。例如，**表格分类/回归 AutoML** 模板还包括**训练方法**、**训练选项**以及**计算和价格**部分。

使用以下说明从**模板库**创建流水线运行：

1. 在 Google Cloud 控制台的**代理平台**部分中，前往**流水线**页面上的**模板库**标签页。

   [转到模板库](https://console.cloud.google.com/agent-platform/pipelines/vertex-ai-templates?hl=zh-cn)
2. 可选：如需过滤流水线模板列表，请在左侧窗格中选择过滤条件。例如，如需仅显示流水线模板，请选择**类型**下的**模板**。
3. 在与您要使用的模板对应的卡片上，点击**创建运行**以打开**创建流水线运行**页面。
4. 在**运行详情**部分中，执行以下操作：

  1. 可选：修改唯一标识流水线运行的默认**运行名称**。

```scdoc
  1. Optional: To schedule recurring pipeline runs, specify the **Run schedule**, as follows:

      1. Select **Recurring**.

      1. Under **Start time**, specify when the schedule becomes active.

          * To schedule the first run to occur immediately after schedule creation, select **Immediately**.

          * To schedule the first run to occur at a specific time and date, select **On**.

      1. In the **Frequency** field, specify the frequency to schedule and execute the
      pipeline runs, using a cron schedule expression based on
      [unix-cron](https://man7.org/linux/man-pages/man5/crontab.5.html).

      1. Under **Ends**, specify when the schedule ends.

          * To indicate that the schedule creates pipeline runs indefinitely, select **Never**.

          * To indicate that the schedule ends on a specific date and time, select **On**, and specify the end date and time for the schedule.

      1. Optional: To specify that the pipeline run uses a custom service account,
      Customer-managed encryption keys (CMEK), or a peered VPC network, click
      **Advanced options**, and then follow these instructions:

          *  To specify a service account, select a service account from the
            **Service account** drop-down list.

              If you don't specify a service account,
              Agent Platform Pipelines runs your pipeline using the default
              Compute Engine service account.

              Learn more about [configuring a service account for use with
              Agent Platform Pipelines](/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project#service-account).

          *  To use a CMEK, select **Use a customer-managed encryption key**. The **Select a customer-managed key** drop-down list appears. In the **Select a customer-managed key** drop-down list, select the key that you want to use.

          *  To use a peered VPC network in this pipeline run, enter the VPC
          network name in the **Peered VPC network** box.

  1. Click **Continue**.
```

1. 在**运行时配置**部分中，配置流水线运行，如下所示：

  1. 在 **Cloud Storage 位置**下，点击**浏览**以选择用于存储流水线输出工件的 Cloud Storage 存储桶，然后点击**选择**。
  2. 可选：如需为流水线运行配置失败政策和缓存，请点击**高级选项**，然后按照以下说明操作：

    - 在**失败政策**下，指定整个流水线的失败政策。[详细了解流水线故障政策](configure-failure-policy.md)。

      - 如需将流水线配置为在一个任务失败后继续安排任务，请选择**运行所有步骤，直到完成**。默认情况下，此选项处于选中状态。
      - 如需将流水线配置为在一个任务失败后失败，请选择**只要有一个步骤失败，就让这个运行作业失败**。

    - 在**缓存配置**下，指定整个流水线的缓存配置。

      - 如需将任务级缓存配置用于流水线中的任务，请选择**不替换任务级缓存配置**。
      - 如需为流水线中的所有任务启用缓存，并替换任何任务级缓存配置，请选择**为所有步骤启用“从缓存读取”（最快）**。
      - 如需为流水线中的所有任务关闭缓存，并替换任何任务级缓存配置，请选择**为所有步骤停用“从缓存读取”（最快）**。

  3. 可选：如果您的流水线具有参数，请在**流水线参数**下指定流水线运行参数。

2. 如需创建流水线运行，请点击**提交**。
