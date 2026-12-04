---
title: "使用 Cloud Storage 备份和恢复文件"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/restore-cloud-storage?hl=zh-cn
---

本页面介绍了如何使用 Cloud Storage 备份和恢复 Gemini Enterprise Agent Platform Workbench 实例上的文件。

## 概览

本指南介绍了使用 Cloud Storage 帮助您备份和恢复 Agent Platform Workbench 实例上的文件的两种方法：

- 将 [Cloud Storage 存储桶装载](../../../index.md#mount-bucket)到 Agent Platform Workbench 实例。
- [将文件导出到 Cloud Storage](../../../index.md#export-to-storage)，然后恢复文件。

## 准备工作

### 所需的角色

如需获得将 Cloud Storage 存储桶装载到 Agent Platform Workbench 实例所需的权限，请让您的管理员为您授予以下 IAM 角色：

- 项目的 [Notebooks Runner](https://docs.cloud.google.com/iam/docs/roles-permissions/notebooks?hl=zh-cn#notebooks.runner) (`roles/notebooks.runner`)
- Agent Platform Workbench 实例的服务账号的 [Storage Object User](https://docs.cloud.google.com/iam/docs/roles-permissions/storage?hl=zh-cn#storage.objectUser) (`roles/storage.objectUser`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

## 装载 Cloud Storage 存储桶

Agent Platform Workbench 实例包含 Cloud Storage 集成，可让您装载 Cloud Storage 存储桶。这意味着您可以在 JupyterLab 界面中浏览存储桶的内容并使用兼容的文件。

您可以访问您的实例在 Agent Platform Workbench 实例所属的项目中有权访问的任何 Cloud Storage 存储桶和文件。

> **注意** ：Agent Platform Workbench 实例对 Cloud Storage 的访问权限取决于您用于授予对您的实例的访问权限的单个用户或服务账号。例如，如果您向特定服务账号授予了对实例的访问权限，则还必须向该服务账号授予要在 JupyterLab 中使用的 Cloud Storage 存储桶的访问权限。

### 启用共享存储空间装载所需的权限

如需在 Agent Platform Workbench 实例中启用共享存储空间装载，请让您的管理员为 Agent Platform Workbench 实例的服务账号授予项目的 `storage.buckets.list` 权限。

如需让**装载共享存储空间**按钮显示在 Agent Platform Workbench 实例的 JupyterLab 界面中，您必须拥有 `storage.buckets.list` 权限。

### 创建存储桶和 Agent Platform Workbench 实例

您必须有权访问 Agent Platform Workbench 实例所属项目中的至少一个 Cloud Storage 存储桶。

1. 如果您需要创建 Cloud Storage 存储桶，请参阅[创建存储桶](https://docs.cloud.google.com/storage/docs/creating-buckets?hl=zh-cn)。
2. 如果您还没有在 Cloud Storage 存储桶所属的项目中[创建 Agent Platform Workbench 实例](create.md)，请创建一个。

### 打开 JupyterLab

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 在 Agent Platform Workbench 实例名称旁边，点击**打开 JupyterLab**。

   您的 Agent Platform Workbench 实例会打开 JupyterLab。

### 装载 Cloud Storage 存储桶

如需装载并访问 Cloud Storage 存储桶，请执行以下操作：

1. 在 JupyterLab 中，确保选中 folder **文件浏览器**标签页。
2. 在左侧边栏中，点击

   ![“装载共享存储空间”按钮](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/icon-mount-shared-storage.png?hl=zh-cn)

    **装载共享存储空间**按钮。如果您没有看到该按钮，请拖动边栏的右侧以展开边栏，直到看到该按钮为止。

   ![左侧边栏右上角的“装载共享存储空间”按钮](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/instances/images/mount-shared-storage-button.png?hl=zh-cn)
3. 在**存储桶名称**字段中，输入要装载的 Cloud Storage 存储桶名称。
4. 点击**装载** (Mount)。
5. 您的 Cloud Storage 存储桶在左侧边栏的**文件浏览器**标签页中显示为文件夹。双击该文件夹可将其打开并浏览其内容。

## 将文件导出到 Cloud Storage 以及从中恢复文件

本部分介绍如何将文件导出到 Cloud Storage，以及如何恢复位于 Cloud Storage 存储桶中的文件。

### 导出到 Cloud Storage

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 在 Agent Platform Workbench 实例名称旁边，点击**打开 JupyterLab**。

   您的 Agent Platform Workbench 实例会打开 JupyterLab。
3. 在 JupyterLab 中，确保选中 folder **文件浏览器**标签页。
4. 在左侧边栏中，点击

   ![“导出到 Cloud Storage”按钮](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/icon-export-to-gcs.png?hl=zh-cn)

    **导出到 Cloud Storage** 按钮。如果您没有看到该按钮，请拖动边栏的右侧以展开边栏，直到看到该按钮为止。
5. 在**提供导出位置**对话框中，输入您要将文件导出到的 Cloud Storage 存储桶名称。如果您需要创建 Cloud Storage 存储桶，请参阅[创建存储桶](https://docs.cloud.google.com/storage/docs/creating-buckets?hl=zh-cn)。

   Agent Platform Workbench 会打开一个新笔记本，其中包含用于将实例的文件导出到 Cloud Storage 的代码。
6. 在此单元中运行代码。

### 从 Cloud Storage 恢复文件

如需将文件恢复到 Agent Platform Workbench 实例，您可以使用 [gcloud storage cp](https://docs.cloud.google.com/sdk/gcloud/reference/storage/cp?hl=zh-cn) 复制文件。

在实例的某个笔记本的单元中运行以下代码：

```bash
!gcloud storage cp URI /home/jupyter/FILE_NAME
```

替换以下内容：

- `URI`：要复制的文件的 gsutil URI，例如：gs://`BUCKET_NAME`/`ZONE`/`INSTANCE_ID`/`FILE_NAME`
- `FILE_NAME`：要复制的文件的名称

如需了解详情，请参阅[从存储桶下载对象](https://docs.cloud.google.com/storage/docs/discover-object-storage-gcloud?hl=zh-cn)。

## 后续步骤

- [使用快照备份和恢复数据](restore-snapshot.md)
- [将笔记本保存到 GitHub](save-to-github.md)
