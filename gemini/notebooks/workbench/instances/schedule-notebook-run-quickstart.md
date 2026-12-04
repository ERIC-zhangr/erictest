---
title: "安排笔记本运行"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/schedule-notebook-run-quickstart?hl=zh-cn
---

# 安排笔记本运行

本页面介绍了如何使用 Gemini Enterprise Agent Platform Workbench 执行程序按小时运行 Python 笔记本文件。

## 准备工作

### 所需的角色

如需获得创建 Agent Platform Workbench 实例并打开 JupyterLab 所需的权限，请让您的管理员为您授予项目的以下 IAM 角色：

- [Notebooks Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/notebooks?hl=zh-cn#notebooks.admin) (`roles/notebooks.admin`)
- [Service Account User](https://docs.cloud.google.com/iam/docs/roles-permissions/iam?hl=zh-cn#iam.serviceAccountUser) (`roles/iam.serviceAccountUser`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

## 创建实例和示例笔记本文件

1. [创建 实例](create-console-quickstart.md#create-instance)。

   > ****注意**： 如果您选择 JupyterLab 4 作为实例的 JupyterLab 版本，
   > 则该实例会使用 Gemini Enterprise Agent Platform 调度器来安排
   > 笔记本执行。**
2. [打开 JupyterLab](create-console-quickstart.md#open-jupyterlab)。
3. [打开新的笔记本文件](create-console-quickstart.md#open-a-new-notebook-file)。
4. 在笔记本文件的第一个单元中，输入以下内容：

   ```python
   # Import datetime
   import datetime

   # Get the time and print it
   datetime.datetime.now()
   print(datetime.datetime.now())
   ```
5. 如需确保笔记本文件已保存，请选择**文件 > 保存笔记本**。

## 向实例的服务帐号授予权限

为了确保实例的服务帐号拥有与 Agent Platform Workbench 执行程序进行交互所需的
 权限，

 请让您的管理员为实例的服务帐号授予项目的
 以下 IAM 角色：

*> **重要提示**：您必须向实例的服务帐号（而不是向您的用户账号）授予这些角色。*如果未能向正确的主账号授予这些角色，可能会导致权限错误。

- [Notebooks Runner](https://docs.cloud.google.com/iam/docs/roles-permissions/notebooks?hl=zh-cn#notebooks.runner) (`roles/notebooks.runner`)
- [Storage Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/storage?hl=zh-cn#storage.admin) (`roles/storage.admin`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您的管理员也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)向实例的服务账号授予所需的权限。

### 限制

在 JupyterLab 4 实例中安排笔记本运行时间时，请考虑以下限制：

- 当在 JupyterLab 4 中安排笔记本运行时，Agent Platform Workbench 会将笔记本在当前状态下的副本存储在 Cloud Storage 中，然后按时间表运行该笔记本副本。如果您修改了原始笔记本，则必须创建新时间表才能运行更新后的笔记本版本。

## 安排运行

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 在实例名称旁边，点击**打开 JupyterLab** 。

   您的 Agent Platform Workbench 实例会打开 JupyterLab。
3. 在 folder **文件浏览器** 文件夹中，
   双击示例笔记本文件以将其打开。
4. 点击

   ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/icon-executor.png?hl=zh-cn)

    **执行**按钮。
5. 在**将笔记本提交到执行程序**对话框的**类型**字段中，选择**基于时间表的周期性执行**。

   默认情况下，执行程序在每小时的 `00` 分钟运行您的笔记本文件。
6. 在**高级选项**中，在 **Cloud Storage 存储桶**字段输入存储桶的名称，然后点击**创建并选择**。执行程序会将笔记本输出存储在 Cloud Storage 存储桶中。
7. 点击**提交**。

   您的笔记本文件将按您设置的时间表自动运行。

> **注意**： 如果实例关停，
> 执行程序仍会按计划运行您的笔记本文件。

完成本文档中描述的任务后，您可以通过删除所创建的资源来避免
继续计费。如需了解详情，请参阅[清理](../../../index.md#clean-up)。

## 查看、共享和导入已执行的笔记本文件

通过使用实例的 JupyterLab 界面，您可以查看笔记本输出，与他人共享结果，并将执行的笔记本文件导入 JupyterLab。

> **注意**：如需使用 Google Cloud 控制台查看和共享执行结果，请在[**执行**](https://console.cloud.google.com/agent-platform/workbench/executions?hl=zh-cn)页面上，点击**查看结果**。

### 查看执行结果

1. 在 JupyterLab 的导航菜单中，点击

   ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/icon-executor.png?hl=zh-cn)

    **笔记本执行程序**按钮。
2. 点击**执行**标签页。
3. 在您要查看的执行下，点击**查看结果**。

   执行程序会在新的浏览器标签页中打开您的结果。

### 共享执行结果

1. 在实例的 JupyterLab 界面的导航菜单中，点击

   ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/icon-executor.png?hl=zh-cn)

    **笔记本执行程序**按钮。
2. 点击**执行**标签页。
3. 在要共享的执行旁边，点击 more_vert 选项菜单，然后选择**共享执行结果**。
4. 按照对话框中的说明授予用户对执行结果的访问权限。

### 将执行的笔记本导入 JupyterLab

1. 在实例的 JupyterLab 界面的导航菜单中，点击

   ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/icon-executor.png?hl=zh-cn)

    **笔记本执行程序**按钮。
2. 点击**执行**标签页。
3. 在要导入的执行旁边，点击 more_vert 选项菜单，然后选择**导入已执行的笔记本**。
4. 如果系统显示**选择内核**对话框，请选择要打开笔记本的内核。

   执行程序会在 JupyterLab 中打开已执行的笔记本文件，并将该笔记本文件存储在 JupyterLab 文件浏览器内名为 **imported_notebook_jobs** 的文件夹中。

## 查看或删除时间表

您可以使用 Google Cloud 控制台或实例的 JupyterLab 界面查看和删除时间表。

### 查看时间表

查看时间表以查看时间表的频率设置或查看笔记本文件执行的最新五个结果。

### 控制台

1. 在 Google Cloud 控制台中，前往**时间表**页面。

   [进入“时间表”](https://console.cloud.google.com/agent-platform/workbench/schedules?hl=zh-cn)
2. 对于要查看的时间表，请点击其时间表名称。

   在**时间表详情**页面上，您可以查看时间表的最近五次执行。
3. 在执行名称旁边，点击**查看结果**以打开已执行的笔记本文件。

   执行程序会在新的浏览器标签页中打开您的结果。

### JupyterLab

1. 在实例的 JupyterLab 界面的导航菜单中，点击

   ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/icon-executor.png?hl=zh-cn)

    **笔记本执行程序**按钮。
2. 点击**时间安排**标签页。
3. 在您要查看的执行下，点击**查看最新执行结果**。

   执行程序会在新的浏览器标签页中打开您的结果。

### 删除时间表

删除时间表不会删除根据该时间表生成的执行。

### 控制台

1. 在 Google Cloud 控制台中，前往**时间表**页面。

   [进入“时间表”](https://console.cloud.google.com/agent-platform/workbench/schedules?hl=zh-cn)
2. 选择要删除的时间表。
3. 点击 delete **删除**。

### JupyterLab

1. 在实例的 JupyterLab 界面的导航菜单中，点击

   ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/icon-executor.png?hl=zh-cn)

    **笔记本执行程序**按钮。
2. 点击**时间安排**标签页。
3. 点击时间表名称。该时间表的**时间表详情**页面随即会在 Google Cloud 控制台中打开。
4. 点击 delete **删除**。

## 清理

为避免因本页中使用的资源导致您的 Google Cloud 账号产生费用，请按照以下步骤操作。

### 删除实例

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 选择要删除的实例。
3. 点击 delete **删除**。

### 删除项目

如果您使用了 Agent Platform Workbench 实例之外的资源，例如创建时间表所需的 Cloud Storage 存储桶，您可能需要删除项目以避免产生额外费用。

1. 在 Google Cloud 控制台中，前往 **管理资源** 页面。

   [转到“管理资源”](https://console.cloud.google.com/iam-admin/projects?hl=zh-cn)
2. 在项目列表中，选择要删除的项目，然后点击**删除**。
3. 在对话框中输入项目 ID，然后点击
   **关闭**以删除项目。

## 后续步骤

> 如需查看在更全面的工作流中安排笔记本运行的示例，
> 请在以下任一环境中运行“训练多类别分类模型以进行广告定位”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/workbench/ads_targetting/training-multi-class-classification-model-for-ads-targeting-usecase.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fworkbench%2Fads_targetting%2Ftraining-multi-class-classification-model-for-ads-targeting-usecase.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fworkbench%2Fads_targetting%2Ftraining-multi-class-classification-model-for-ads-targeting-usecase.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/workbench/ads_targetting/training-multi-class-classification-model-for-ads-targeting-usecase.ipynb)
