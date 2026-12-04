---
title: "在 Colab Enterprise 中连接到运行时"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/colab/connect-to-runtime?hl=zh-cn
---

本页面介绍了如何在 Colab Enterprise 中连接到运行时。

如需在笔记本中运行代码，您必须连接到运行时。运行时是运行代码的计算资源。

## 准备工作

## 使用不同方法连接

本页面介绍了如何使用以下方法连接到运行时：

- [使用默认运行时](../../index.md#default)
- [连接到现有运行时](../../index.md#existing)
- [创建运行时](../../index.md#create)

## 使用默认运行时

本部分介绍了如何连接到默认运行时。

### 所需的角色

如需获得连接到 Colab Enterprise 笔记本中的默认运行时所需的权限，请让您的管理员为您授予项目的 Colab Enterprise User ([`roles/aiplatform.colabEnterpriseUser`](../../machine-learning/general/access-control.md#aiplatform.colabEnterpriseUser)) IAM 角色。如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

> 一个或多个必需的角色可提供 `dataform.repositories.list` 权限。在项目中被授予 `dataform.repositories.list` 权限或 [Code Creator (`roles/dataform.codeCreator`)](https://docs.cloud.google.com/dataform/docs/access-control?hl=zh-cn#dataform.codeCreator) 角色的用户可以使用 Dataform API 或 Dataform 命令行界面 (CLI) 列出该项目中代码资产的名称。使用 BigQuery Studio 的非管理员只能看到他们创建或与他们共享的代码资产。

### 连接到默认运行时

当您首次在笔记本中运行代码时，Colab Enterprise 会自动连接到默认运行时，除非您[指定了其他运行时](../../index.md#connect-existing)。

如需连接到默认运行时而不运行代码，请执行以下操作：

1. 在 Google Cloud 控制台中，前往 Colab Enterprise **我的笔记本**页面。

   [前往我的笔记本](https://console.cloud.google.com/agent-platform/colab/notebooks?hl=zh-cn)
2. 在**区域**菜单中，选择包含笔记本的区域。
3. 点击您要打开的笔记本。如果您尚未创建笔记本，请[创建一个笔记本](https://docs.cloud.google.com/colab/docs/create-console-quickstart?hl=zh-cn#create)。
4. 在笔记本中，点击**连接** 。

   ![](https://docs.cloud.google.com/static/colab/images/connect-button.png?hl=zh-cn)
5. 如果这是您第一次连接到启用了最终用户凭据的运行时，系统会显示**登录**对话框。

   > 默认运行时默认启用了最终用户凭据。如需使用无权访问用户凭据的运行时，请[创建一个未启用最终用户凭据的运行时模板](https://docs.cloud.google.com/colab/docs/create-runtime-template?hl=zh-cn)。

   如需为 Colab Enterprise 授予对用户凭据的访问权限，请完成以下步骤：

  1. 在**登录**对话框中，点击您的用户账号。
  2. 选择**查看、修改、配置和删除您的 Google Cloud 数据...**，为 Colab Enterprise 授予对用户凭证的访问权限。

     ![复选框在“查看、修改、配置和删除您的 Google Cloud 数据，并查看您的 Google 账号的电子邮件地址”句子的旁边。](https://docs.cloud.google.com/static/colab/images/access-checkbox.png?hl=zh-cn)
  3. 点击**继续**。

Colab Enterprise 会连接到默认运行时。如果默认运行时未运行，Colab Enterprise 会启动默认运行时，然后连接到该运行时。

## 连接到现有运行时

本部分介绍了如何使用**连接到 Agent Platform 运行时** 对话框连接到现有运行时。

### 所需的角色

如需获得连接到 Colab Enterprise 笔记本中的现有运行时所需的权限，请让您的管理员为您授予项目的 Colab Enterprise User ([`roles/aiplatform.colabEnterpriseUser`](../../machine-learning/general/access-control.md#aiplatform.colabEnterpriseUser)) IAM 角色。如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

> 一个或多个必需的角色可提供 `dataform.repositories.list` 权限。在项目中被授予 `dataform.repositories.list` 权限或 [Code Creator (`roles/dataform.codeCreator`)](https://docs.cloud.google.com/dataform/docs/access-control?hl=zh-cn#dataform.codeCreator) 角色的用户可以使用 Dataform API 或 Dataform 命令行界面 (CLI) 列出该项目中代码资产的名称。使用 BigQuery Studio 的非管理员只能看到他们创建或与他们共享的代码资产。

### 连接到现有运行时

如需连接到现有运行时，请执行以下操作：

1. 在 Google Cloud 控制台中，前往 Colab Enterprise **我的笔记本**页面。

   [前往我的笔记本](https://console.cloud.google.com/agent-platform/colab/notebooks?hl=zh-cn)
2. 在**区域**菜单中，选择包含笔记本的区域。
3. 点击您要打开的笔记本。如果您尚未创建笔记本，请[创建一个笔记本](https://docs.cloud.google.com/colab/docs/create-console-quickstart?hl=zh-cn#create)。
4. 在笔记本中，点击**其他连接选项** 展开箭头，
   然后选择**连接到运行时** 。

   ![](https://docs.cloud.google.com/static/colab/images/additional-connection-options.png?hl=zh-cn)

   系统会打开**连接到 Agent Platform 运行时** 对话框。
5. 对于**选择运行时**，
    请选择**连接到现有运行时**。
6. 对于**选择现有运行时选项**，请选择要连接的运行时。如果列表中没有任何运行时，请[创建运行时](../../index.md#create)或[连接到默认运行时](../../index.md#default)。
7. 点击**连接**。
8. 如果运行时启用了最终用户凭据，并且这是您第一次连接到启用了最终用户凭据的运行时，系统会显示**登录**对话框。

   > 如需使用无权访问用户凭据的运行时，请[创建一个未启用最终用户凭据的运行时模板](https://docs.cloud.google.com/colab/docs/create-runtime-template?hl=zh-cn)。

   如需为 Colab Enterprise 授予对用户凭据的访问权限，请完成以下步骤：

  1. 在**登录**对话框中，点击您的用户账号。
  2. 选择**查看、修改、配置和删除您的 Google Cloud 数据...**，为 Colab Enterprise 授予对用户凭证的访问权限。

     ![复选框在“查看、修改、配置和删除您的 Google Cloud 数据，并查看您的 Google 账号的电子邮件地址”句子的旁边。](https://docs.cloud.google.com/static/colab/images/access-checkbox.png?hl=zh-cn)
  3. 点击**继续**。

Colab Enterprise 会连接到运行时。如果运行时未运行，Colab Enterprise 会启动运行时，然后连接到该运行时。

## 创建运行时

本部分介绍了如何创建运行时并使用**连接到 Agent Platform 运行时** 对话框连接到该运行时。或者，您也可以[创建 一个运行时，方法是转到**运行时**标签页](https://docs.cloud.google.com/colab/docs/create-runtime?hl=zh-cn)。

### 所需的角色

如需获得在 Colab Enterprise 中创建运行时所需的权限，请让您的管理员为您授予项目的 Colab Enterprise Admin ([`roles/aiplatform.colabEnterpriseAdmin`](../../machine-learning/general/access-control.md#aiplatform.colabEnterpriseAdmin)) IAM 角色。如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

> 一个或多个必需的角色可提供 `dataform.repositories.list` 权限。在项目中被授予 `dataform.repositories.list` 权限或 [Code Creator (`roles/dataform.codeCreator`)](https://docs.cloud.google.com/dataform/docs/access-control?hl=zh-cn#dataform.codeCreator) 角色的用户可以使用 Dataform API 或 Dataform 命令行界面 (CLI) 列出该项目中代码资产的名称。使用 BigQuery Studio 的非管理员只能看到他们创建或与他们共享的代码资产。

### 创建运行时并连接到该运行时

如需创建运行时并使用**连接到 Agent Platform 运行时** 对话框连接到该运行时，请执行以下操作：

1. 在 Google Cloud 控制台中，前往
    Colab Enterprise **我的笔记本** 页面。

   [前往我的笔记本](https://console.cloud.google.com/agent-platform/colab/notebooks?hl=zh-cn)
2. 在**区域**菜单中，选择包含笔记本的区域。
3. 点击您要打开的笔记本。如果您尚未创建笔记本，请[创建一个笔记本](https://docs.cloud.google.com/colab/docs/create-console-quickstart?hl=zh-cn#create)。
4. 在笔记本中，点击**其他连接选项** 展开箭头，
   然后选择**连接到运行时** 。

   ![](https://docs.cloud.google.com/static/colab/images/additional-connection-options.png?hl=zh-cn)

   系统会打开**连接到 Agent Platform 运行时** 对话框。
5. 在**选择运行时** 部分，
    选择 **创建新的运行时**。
6. 在**运行时模板**菜单中，选择一个运行时模板。如果未列出任何运行时模板，请[创建运行时模板](https://docs.cloud.google.com/colab/docs/create-runtime-template?hl=zh-cn)。
7. 在**运行时名称**字段中，输入运行时的名称。
8. 点击**连接**。
9. 如果您选择的运行时模板启用了最终用户凭据，并且这是您第一次连接到启用了最终用户凭据的运行时，系统会显示**登录**对话框。

   > 如需使用无权访问用户凭据的运行时，请[创建一个未启用最终用户凭据的运行时模板](https://docs.cloud.google.com/colab/docs/create-runtime-template?hl=zh-cn)。

   如需为 Colab Enterprise 授予对用户凭据的访问权限，请完成以下步骤：

  1. 在**登录**对话框中，点击您的用户账号。
  2. 选择**查看、修改、配置和删除您的 Google Cloud 数据...**，为 Colab Enterprise 授予对用户凭证的访问权限。

     ![复选框在“查看、修改、配置和删除您的 Google Cloud 数据，并查看您的 Google 账号的电子邮件地址”句子的旁边。](https://docs.cloud.google.com/static/colab/images/access-checkbox.png?hl=zh-cn)
  3. 点击**继续**。

Colab Enterprise 会启动默认运行时，然后连接到该运行时。

## 运行时管理

默认情况下，当您创建运行时时，您会自动获得删除 (`aiplatform.googleapis.com/notebookRuntimes.delete`) 和启动 (`aiplatform.googleapis.com/notebookRuntimes.start`) 该运行时所需的权限。

如需了解如何管理运行时（包括如何删除、启动或断开与运行时的连接），请参阅[管理运行时](https://docs.cloud.google.com/colab/docs/manage-runtimes?hl=zh-cn)。

## 问题排查

本部分介绍了如何解决在 Colab Enterprise 中连接到运行时的问题。

### 无法连接到运行时

此问题有多种原因。最常见的原因如下：

#### 浏览器屏蔽第三方 Cookie

您使用的浏览器会屏蔽 Colab Enterprise 用于与运行时建立 HTTPS 连接的第三方 Cookie。

如需解决此问题，请配置浏览器的设置，以允许来自网域 `*.aiplatform-notebook.googleusercontent.com` 的 `DATALAB_TUNNEL_TOKEN` 第三方 Cookie。

#### 网络阻止流向笔记本网域的出站流量

网络的防火墙规则阻止流向 `*.aiplatform-notebook.cloud.google.com` 或 `*aiplatform.googleapis.com` 的出站流量。

如需解决此问题，请配置网络的防火墙规则，以允许流向 `*.aiplatform-notebook.cloud.google.com` 和 `*aiplatform.googleapis.com` 的出站流量。

## 后续步骤

- 详细了解[运行时和运行时模板](https://docs.cloud.google.com/colab/docs/runtimes?hl=zh-cn)。
- [创建运行时模板](https://docs.cloud.google.com/colab/docs/create-runtime-template?hl=zh-cn)。
- 如需查找可帮助您快速启动项目的笔记本，请参阅[笔记本库](https://console.cloud.google.com/agent-platform/colab/notebook-gallery?hl=zh-cn)。
