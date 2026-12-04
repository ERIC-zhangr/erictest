---
title: "将日志路由到 Cloud Pub/Sub 接收器"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/route-pubsub?hl=zh-cn
---

您可以将流水线日志路由到 Cloud Pub/Sub 接收器，以构建事件驱动型架构。您还可以将流水线日志同步到可观测性工具。如需详细了解如何将日志路由到 Cloud Pub/Sub 接收器，请参阅[查看路由到 Pub/Sub 的日志](https://docs.cloud.google.com/logging/docs/export/pubsub?hl=zh-cn)。

本部分介绍如何创建 Pub/Sub 主题、将流水线作业日志路由到 Pub/Sub 主题（即接收器），并验证发布到 Pub/Sub 主题的日志。然后，您可以让下行应用订阅 Pub/Sub 主题，以支持事件驱动型架构，或近乎实时地将流水线日志与可观测性工具同步。

按照以下说明设置 Pub/Sub 接收器，并在 Google Cloud 控制台上查看路由到该接收器的日志：

1. 创建 Pub/Sub 主题。如需了解详情，请参阅[在 Cloud Pub/Sub 文档中创建主题](https://docs.cloud.google.com/pubsub/docs/create-topic?hl=zh-cn#create_a_topic)。
2. 在 Google Cloud 控制台的**订阅**页面上，为 Pub/Sub 主题创建拉取订阅。如需了解详情，请参阅[创建拉取订阅](https://docs.cloud.google.com/pubsub/docs/create-subscription?hl=zh-cn#create_a_pull_subscription)。
3. 从导航菜单中选择 **Logging**，然后点击**转到日志路由器**：

   [转到“日志路由器”](https://console.cloud.google.com/logs/router?hl=zh-cn)
4. 在包含要路由的日志的项目中，点击**创建接收器**。
5. 为接收器输入名称和说明，然后点击**下一步**。
6. 在**服务**列表中，选择 **Cloud Pub/Sub 主题**。
7. 在**目标**列表中，选择您创建的 Pub/Sub 主题，然后点击**下一步**。
8. 在**选择要包含在接收器中的日志**下，指定以下包含过滤器：

   ```
   resource.type="aiplatform.googleapis.com/PipelineJob"
   ```
9. 点击**创建接收器**。
10. 在**订阅**页面上，点击订阅 ID。

    [进入“订阅”页面](https://console.cloud.google.com/cloudpubsub/subscription/list?hl=zh-cn)
11. 点击您创建的订阅 ID。
12. 在订阅详情页面上，点击**消息**标签页。
13. 如需拉取和查看流水线作业日志，请点击**拉取**。
