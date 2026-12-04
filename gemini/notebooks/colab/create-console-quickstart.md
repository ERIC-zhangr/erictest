---
title: "使用 Google Cloud 控制台创建 Colab Enterprise 笔记本"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/colab/create-console-quickstart?hl=zh-cn
---

# 使用 Google Cloud 控制台创建 Colab Enterprise 笔记本

了解如何使用 Google Cloud 控制台创建 Colab Enterprise 笔记本并在默认运行时中运行代码。本页面还介绍了如何重命名、导入和删除笔记本。

## 准备工作

### 所需的角色

如需获得创建 Colab Enterprise 笔记本并在运行时运行笔记本代码所需的权限，请让您的管理员为您授予项目的 Colab Enterprise User ([`roles/aiplatform.colabEnterpriseUser`](../../machine-learning/general/access-control.md#aiplatform.colabEnterpriseUser)) IAM 角色。如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

> 一个或多个必需的角色可提供 `dataform.repositories.list` 权限。在项目中被授予 `dataform.repositories.list` 权限或 [Code Creator (`roles/dataform.codeCreator`)](https://docs.cloud.google.com/dataform/docs/access-control?hl=zh-cn#dataform.codeCreator) 角色的用户可以使用 Dataform API 或 Dataform 命令行界面 (CLI) 列出该项目中代码资产的名称。使用 BigQuery Studio 的非管理员只能看到他们创建或与他们共享的代码资产。

## 创建笔记本

如需使用 Google Cloud 控制台创建 Colab Enterprise 笔记本，请执行以下操作：

1. 在 Google Cloud 控制台中，前往 Colab Enterprise **我的笔记本**页面。

   [前往我的笔记本](https://console.cloud.google.com/agent-platform/colab/notebooks?hl=zh-cn)
2. 在**区域**菜单中，选择要创建笔记本的区域。
3. 点击 add_box **新建
    笔记本**。

   Agent Platform 会创建并打开您的笔记本。

完成本文档中描述的任务后，您可以通过删除所创建的资源来避免
继续计费。如需了解详情，请参阅[清理](../../index.md#clean-up)。

## 在默认运行时中运行代码

如需在默认运行时中运行 Colab Enterprise 笔记本的代码，请执行以下操作：

1. 在 Google Cloud 控制台中，前往 Colab Enterprise **我的笔记本**页面。

   [前往我的笔记本](https://console.cloud.google.com/agent-platform/colab/notebooks?hl=zh-cn)
2. 在**区域**菜单中，选择包含笔记本的区域。
3. 点击您要打开的笔记本。
4. 将指针悬停在要运行的代码单元上，然后点击

   ![](https://docs.cloud.google.com/static/colab/images/icon-run-cell.png?hl=zh-cn)

    **运行单元**按钮。
5. 如果这是您第一次连接到启用了最终用户凭据的运行时，系统会显示**登录**对话框。

   > 默认运行时启用了最终用户凭证，可更轻松地[运行与 Google Cloud互动的代码](https://docs.cloud.google.com/colab/docs/run-code-adc?hl=zh-cn)。

   如需为 Colab Enterprise 授予对用户凭据的访问权限，请完成以下步骤：

  1. 在**登录**对话框中，点击您的用户账号。
  2. 选择**查看、修改、配置和删除您的 Google Cloud 数据...**，为 Colab Enterprise 授予对用户凭证的访问权限。

     ![复选框在“查看、修改、配置和删除您的 Google Cloud 数据，并查看您的 Google 账号的电子邮件地址”句子的旁边。](https://docs.cloud.google.com/static/colab/images/access-checkbox.png?hl=zh-cn)
  3. 点击**继续**。

运行时启动后，Colab Enterprise 会连接到运行时并运行单元中的代码。

## 重命名笔记本

如需重命名 Colab Enterprise 笔记本，请执行以下操作：

1. 在 Google Cloud 控制台中，前往 Colab Enterprise **我的笔记本**页面。

   [前往我的笔记本](https://console.cloud.google.com/agent-platform/colab/notebooks?hl=zh-cn)
2. 在**区域** 菜单中，选择包含笔记本的区域。
3. 在要重命名的笔记本旁边，点击
    more_vert**操作** 菜单，
    然后选择 **重命名**。
4. 在**重命名笔记本**对话框中，更改笔记本的名称，然后点击**重命名**。

## 导入笔记本

如需将笔记本导入到 Colab Enterprise，请执行以下操作：

1. 在 Google Cloud 控制台中，前往 Colab Enterprise **我的笔记本**页面。

   [前往我的笔记本](https://console.cloud.google.com/agent-platform/colab/notebooks?hl=zh-cn)
2. 在**区域**菜单中，选择要在其中导入笔记本的区域。
3. 点击 upload **导入**。
4. 在**导入笔记本**对话框中，选择**导入来源**。
5. 如果您选择：

   > 笔记本必须小于 20 MB。

  - **您的电脑**，请前往并选择要导入的笔记本文件。
  - **Cloud Storage**，请前往并选择 Cloud Storage 中的笔记本。
  - **网址**，请输入要导入的笔记本文件的网址。

6. 如需添加其他笔记本，请点击 add_box **添加笔记本**。
7. 添加要导入的笔记本后，点击**导入**。

   Colab Enterprise 会导入您的笔记本文件。

## 清理

为避免因本页中使用的资源导致您的 Google Cloud 账号产生费用，请按照以下步骤操作。

为避免因本教程中使用的资源导致您的 Google Cloud 账号产生费用，请删除包含这些资源的项目，或者保留该项目但删除各个资源。

### 删除项目

1. 在 Google Cloud 控制台中，前往 **管理资源** 页面。

   [转到“管理资源”](https://console.cloud.google.com/iam-admin/projects?hl=zh-cn)
2. 在项目列表中，选择要删除的项目，然后点击**删除**。
3. 在对话框中输入项目 ID，然后点击
   **关闭**以删除项目。

### 删除笔记本

如需删除 Colab Enterprise 笔记本，请执行以下操作：

1. 在 Google Cloud 控制台中，前往 Colab Enterprise **我的笔记本**页面。

   [前往我的笔记本](https://console.cloud.google.com/agent-platform/colab/notebooks?hl=zh-cn)
2. 在**区域**菜单中，选择包含要删除的笔记本的区域。
3. 在要删除的笔记本旁边，点击 more_vert **操作**菜单，然后选择 delete **删除笔记本**。
4. 在**删除笔记本**对话框中，点击**确认**。

## 后续步骤

- 阅读 [Colab Enterprise 简介](https://docs.cloud.google.com/colab/docs/introduction?hl=zh-cn)。
- 如需查找可帮助您快速启动项目的笔记本，请参阅[笔记本库](https://console.cloud.google.com/agent-platform/colab/notebook-gallery?hl=zh-cn)。
- [连接到运行时](https://docs.cloud.google.com/colab/docs/connect-to-runtime?hl=zh-cn)。
