---
title: "前提条件"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/prerequisites?hl=zh-cn
---

在开始本教程之前，您需要拥有一个 Google Cloud 账号和一个已启用结算功能的Google Cloud 项目。以下步骤将指导您满足这些前提条件。

## 创建 Google Cloud 账号

如果您没有 Google Cloud 账号，请前往 [https://console.cloud.google.com/](https://console.cloud.google.com/?hl=zh-cn) 创建一个账号。

## 创建 Google Cloud 项目

如果您有要用于本教程的 Google Cloud 项目，则可以跳过此步骤并转到[查找项目 ID](../../../index.md#find-project-id) 部分。否则，请按照[设置项目](../../start/cloud-environment.md#set_up_a_project)中的步骤操作。如需了解详情，请参阅[创建和管理项目](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn)。

## 查找您的 Google Cloud 项目 ID

Google Cloud 项目 ID 是一个唯一字符串，用于将您的项目与 Google Cloud中的所有其他项目区分开来。在本教程中，您将使用 Google Cloud 项目 ID 初始化 Agent Platform SDK for Python。如果您知道自己的Google Cloud 项目 ID，可以跳过此步骤。

如需查找您的 Google Cloud 项目 ID，请执行以下操作：

1. 在 Google Cloud 控制台中，点击顶部菜单中的项目列表。
2. 在随即显示的对话框中，找到您的项目。如果您没有看到自己的项目，可能需要选择其他[组织](https://docs.cloud.google.com/resource-manager/docs/creating-managing-organization?hl=zh-cn)。选择**无组织**可查看未与组织关联或与您无权查看的组织关联的项目。

   如需查找您最近未访问过的 Google Cloud 项目，您可能需要点击**全部**，而不是**最近**或**已加星标**。
3. 找到项目后，记下 **ID** 列中的 Google Cloud 项目 ID。

![查找项目 ID](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/images/find-project-id.png?hl=zh-cn)
