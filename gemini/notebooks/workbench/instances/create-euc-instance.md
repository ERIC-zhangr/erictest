---
title: "创建具有用户凭证访问权限的 Agent Platform Workbench 实例"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-euc-instance?hl=zh-cn
---

本页面介绍了如何创建通过用户凭据访问 Google Cloud 服务和 API 的 Gemini Enterprise Agent Platform Workbench 实例。

您的用户凭据是与您的 Google 账号相关联的凭据。用户凭据决定了您的 Google 账号可以访问哪些 Google Cloud 服务和 API。

默认情况下，当您在 Agent Platform Workbench 实例中运行代码时，您的实例可以使用与实例服务账号关联的凭据访问 Google Cloud 服务和 API。这意味着，您的实例具有与服务账号相同的 Google Cloud 访问权限。

本页面介绍了如何创建和配置实例，使其具有与您的用户凭据相同的 Google Cloud 访问权限。

## 概览

Agent Platform Workbench 使用由 Google 管理的全局 OAuth 客户端来管理用户凭证访问权限，该权限的范围限定为用户项目中的 Google Cloud 资源。用户必须针对每个 Agent Platform Workbench 实例向 OAuth 客户端授予管理其凭证的同意声明。此操作只需针对每个实例执行一次，通过在 Google Cloud 控制台中点击**打开 JupyterLab** 按钮时打开的对话框完成。

用于创建 Agent Platform Workbench 实例的服务账号是以下服务代理：

`service-PROJECT_NUMBER@gcp-sa-notebooks-vm.iam.gserviceaccount.com`。

此服务代理可为导出日志等基础服务提供有限的权限。如果启用了最终用户凭证，用户将无法指定其他服务账号。

启用了最终用户凭证的实例在虚拟机资源上附加了 `notebooks-managed-euc: true` Compute Engine 标签和 `euc-enabled: true` 元数据键，以表示功能已启用。

## 创建使用启动后脚本的实例

您可以使用启动后脚本在实例启动后执行操作。如果您在 Agent Platform Workbench 实例上启用最终用户凭证，则凭证在启动时不可用。只有在实例所有者首次访问 JupyterLab 界面后，这些凭证才可用。由于存在此延迟，您的脚本必须先轮询凭证是否可用，然后再运行需要身份验证的命令。为了让脚本能够运行，您必须向实例的服务账号授予从其 Cloud Storage 位置读取脚本文件的权限。出于安全考虑，实例创建后，您无法更改脚本位置。

面向具有最终用户凭证的实例的启动后脚本支持功能处于非公开正式版阶段。如需了解如何访问此版本，请参阅[访问权限请求页面](https://docs.google.com/forms/d/e/1FAIpQLSdzNZUFsRRbB0KaMCObGUYzIo6lK3X2tO7JZOm_DZrUhBYw5Q/viewform?hl=zh-cn)。

## 限制

在规划项目时，请考虑以下限制：

- Agent Platform Workbench 使用 Google 管理的全局 OAuth 客户端来管理用户凭证访问权限。组织无法实施精细的控制措施、访问 OAuth 客户端，也无法使用日志记录来检查 OAuth 客户端的使用情况。
- 为了保护使用托管式用户凭证的 Agent Platform Workbench 实例的安全性，**用户不能**执行以下操作：

  - 使用 SSH 访问实例。
  - 运行 [Compute Engine 启动脚本](https://docs.cloud.google.com/compute/docs/instances/startup-scripts/linux?hl=zh-cn)。
  - 访问详细的虚拟机页面。
  - 使用非 Google 创建的图片。

- 不支持使用[第三方凭证](create-third-party-instance.md)，因为 OAuth 客户端仅支持 Google 管理的 OAuth 凭证。

## 准备工作

### 所需的角色

如需获得创建 Agent Platform Workbench 实例所需的权限，请让您的管理员为您授予项目的 [Notebooks Runner](https://docs.cloud.google.com/iam/docs/roles-permissions/notebooks?hl=zh-cn#notebooks.runner) (`roles/notebooks.runner`) IAM 角色。

 如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

## 创建单个用户实例

如需使用 Google Cloud 控制台创建 Agent Platform Workbench 实例，请执行以下操作：

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 点击 add_box **新建**。
3. 在**新建实例**对话框中，点击**高级选项**。
4. 在**创建实例**对话框的**详细信息**部分中，为新实例提供以下信息：

  - **名称**：为新实例提供名称。 名称必须以字母开头，后面最多可跟 62 个小写字母、数字或连字符 (-)，但不能以连字符结尾。
  - **区域**和**可用区**：为新实例选择区域和可用区。为获得最佳网络性能，请选择与您的地理位置最近的区域。
    查看可用的 [Agent Platform Workbench 位置](../../../machine-learning/general/locations.md#instances)。

5. 在 **IAM 和安全性**部分中，选择**单个用户**。
6. 在**用户邮箱**字段中，输入要授予访问权限的用户账号。如果指定用户不是实例的创建者，您必须向指定用户授予实例的服务账号的 [Service Account User 角色](https://docs.cloud.google.com/iam/docs/service-account-permissions?hl=zh-cn#user-role) (`roles/iam.serviceAccountUser`)。
7. 选择**启用托管式最终用户凭证**。
8. 完成实例创建对话框的其余部分，然后点击**创建**。

   Agent Platform Workbench 会创建实例并自动启动该实例。当实例可供使用时，Agent Platform Workbench 会在 Google Cloud 控制台中激活**打开 JupyterLab** 链接。
9. 用户必须针对每个 Agent Platform Workbench 实例向 OAuth 客户端授予管理其凭证的同意声明。每个实例只需授予一次同意声明。如需授予同意声明，请点击**打开 JupyterLab**，然后完成显示的对话框。

   如果您尝试在未授予同意声明的情况下访问实例，JupyterLab 会显示一条消息，提示您通过从Google Cloud 控制台打开 JupyterLab 来进行身份验证。
10. 如需验证您的最终用户凭证是否可在 JupyterLab 中使用，请在 JupyterLab 中打开终端，然后输入以下命令：

    ```bash
    gcloud auth list
    ```

## 使用您的用户凭据对实例进行身份验证

Agent Platform Workbench 可以使用应用默认凭据 (ADC)，通过您的用户凭证向 Google Cloud 服务和 API 进行身份验证。本部分介绍在存在任何限制导致您无法启用受管理的凭证时，如何向 ADC 提供您的用户凭证。

身份验证步骤取决于您是使用 Google 账号还是第三方凭据。

### Google 账号

在您能够访问实例上的 JupyterLab 后，请执行以下操作：

1. 在 Google Cloud 控制台中，前往**实例**页面。

   [转到实例](https://console.cloud.google.com/agent-platform/workbench/instances?hl=zh-cn)
2. 在实例名称旁边，点击**打开 JupyterLab**。
3. 在 JupyterLab 中，选择**文件 > 新建 > 终端**。
4. 在终端窗口中，运行以下命令：

   ```bash
   gcloud auth login
   ```
5. 输入 `Y`。
6. 按照说明复制验证码，然后将其输入到终端中。

### 第三方凭据

如果您[使用第三方凭据创建了实例](create-third-party-instance.md)，那么在 JupyterLab 代理可用后，请执行以下操作：

1. 使用联合 JupyterLab 代理打开 JupyterLab。
2. 在 JupyterLab 中，选择**文件 > 新建 > 终端**。
3. 使用无头登录创建员工身份联合[凭据文件](https://docs.cloud.google.com/iam/docs/workforce-sign-in-okta?hl=zh-cn)。
4. 在终端窗口中，运行以下命令：

   ```bash
   gcloud auth login --cred-file="CREDENTIAL_FILE"
   ```

   将 `CREDENTIAL_FILE` 替换为您创建的凭据文件的路径和名称。
5. 按照说明通过第三方身份验证门户进行身份验证。
6. 使用以下命令确认是否可以通过实例访问您的凭据：

   ```bash
   gcloud auth list
   ```
