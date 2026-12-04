---
title: "使用 Google Cloud 控制台创建实例"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-console-quickstart?hl=zh-cn
---

# 使用 Google Cloud 控制台创建实例

了解如何创建 Gemini Enterprise Agent Platform Workbench 实例
并使用 Google Cloud 控制台打开 JupyterLab。
本页面还介绍如何停止、启动、重置或删除实例。

## 准备工作

> **注意** ：您可以使用[Notebooks API](../reference/rest.md)管理 Agent Platform Workbench 资源。如需管理
>       Agent Platform 资源，请参阅
>       [Agent Platform API](../../../reference/rest.md)。

### 所需的角色

如需获得创建和管理 Agent Platform Workbench 实例所需的权限，请让您的管理员为您授予项目的[Notebooks Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/notebooks?hl=zh-cn#notebooks.admin) (`roles/notebooks.admin`) IAM 角色。如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

## 创建实例

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 点击 add_box **新建**。
3. 对于**名称**，输入 `my-instance`。
4. 点击**创建**。

完成本文档中描述的任务后，您可以通过删除所创建的资源来避免继续计费。如需了解详情，请参阅[清理](../../../index.md#clean-up)。

## 打开 JupyterLab

创建实例后，Agent Platform Workbench 会自动启动该实例。在实例预配期间，**打开 JupyterLab** 链接最初处于停用状态。
请等待实例状态变为活跃状态。

当实例可供使用时，在实例名称旁边，点击**打开 JupyterLab** 。

您的 Agent Platform Workbench 实例会打开 JupyterLab。

## 打开新的笔记本文件

1. 在 JupyterLab 中，选择 **文件 > 新建 > 笔记本**。
2. 在**选择内核**对话框中，选择 **Python 3**，然后点击**选择**。

   系统会打开您的新笔记本文件。

## 停止实例

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 选择要停止的实例。
3. 点击 square **停止**。

## 启动实例

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 选择要启动的实例。
3. 点击 arrow_right **开始**。

## 重置实例

重置实例会强制清除实例内存中的内容，并将实例重置为初始状态。如需详细了解重置实例的工作原理，请参阅[重置操作](https://docs.cloud.google.com/compute/docs/instances/suspend-stop-reset-instances-overview?hl=zh-cn#resetting-instance)。

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 选择要重置的实例。
3. 点击

   ![“重置”图标](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/reset.png?hl=zh-cn)

   **重置**，然后点击**重置**进行确认。

## 清理

为避免因本页中使用的资源导致您的 Google Cloud 账号产生费用，请按照以下步骤操作。

如果您为了解 Agent Platform Workbench 实例而创建了一个新项目
但现在不再需要该项目，则
[删除项目](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#shutting_down_projects)。

如果您使用的是现有 Google Cloud 项目，请删除您创建的资源
，以避免您的账号产生费用：

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 选择包含要删除的实例的行。
3. 点击 delete **删除**。
   （您可能需要点开 more_vert 选项菜单才能看到**删除**按钮，具体取决于您的窗口大小。）
4. 点击**确认**进行确认。

## 后续步骤

1. 阅读 [Agent Platform Workbench 实例](../introduction.md)
   简介。
2. 如需使用笔记本帮助您开始使用 Gemini Enterprise Agent Platform 和
    其他 Google Cloud 服务，请参阅
    [Agent Platform 笔记本教程](../../../machine-learning/tutorials/jupyter-notebooks.md)。
