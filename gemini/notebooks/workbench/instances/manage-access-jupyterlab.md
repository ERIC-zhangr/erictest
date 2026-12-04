---
title: "管理对 Agent Platform Workbench 实例的 JupyterLab 界面的访问权限"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-access-jupyterlab?hl=zh-cn
---

本页面介绍了如何授予对 Gemini Enterprise Agent Platform Workbench 实例的 JupyterLab
界面的访问权限。

您可以通过 Agent Platform Workbench 实例的访问模式来控制对该实例的 JupyterLab
界面的访问权限。
您可以在创建 Agent Platform Workbench 实例时设置 JupyterLab
访问模式。
创建笔记本后，访问模式便无法更改。

JupyterLab 访问模式决定了谁可以使用实例的 JupyterLab 界面。该访问模式还决定了在实例与其他 Google Cloud 服务交互时所使用的凭证。

## 访问权限限制

向主账号授予对 Agent Platform Workbench 实例的 JupyterLab
界面的访问权限不会授予对该实例本身的访问权限。例如，
要启动、停止或重置实例，您必须通过在实例上设置
[IAM 政策](https://docs.cloud.google.com/iam/docs/policies?hl=zh-cn)来授予主账号
执行这些操作的权限。
如需授予对 Agent Platform Workbench 实例的访问权限，
请参阅[管理对 Agent Platform Workbench 实例的访问权限](manage-access.md)。

> **注意** ：当您撤消用户对
> Agent Platform Workbench 实例的 IAM 权限时，用户可能仍可以使用
> 现有浏览器会话访问 JupyterLab 网页界面，最长可达 5 天。如需立即阻止访问，请停止或重置 Agent Platform Workbench
> 实例。

## JupyterLab 访问模式

Agent Platform Workbench 实例支持以下访问模式：

- [仅限单个用户](../../../index.md#single-user-only)：“**仅限单个用户**”访问模式
  仅授予对您指定的用户的访问权限。
- [服务账号](../../../index.md#service-account)：**服务账号**访问模式可授予对服务账号的访问权限。您可以通过此服务账号授予一个或多个用户的访问权限。

> **注意**：如需通过单个用户选项或服务账号授予对实例的访问权限，您必须使用个人用户账号电子邮件地址。不支持群组访问。

## 仅限单个用户

在您创建配置了**仅限单个用户** 访问权限的 Agent Platform Workbench
实例时，可以指定一个用户账号。
指定的用户账号是唯一有权访问 JupyterLab
界面的用户。如果指定用户不是实例的创建者，您必须向指定用户授予实例的服务账号的 [Service Account User 角色](https://docs.cloud.google.com/iam/docs/service-accounts?hl=zh-cn#user-role) (`roles/iam.serviceAccountUser`)。如果
实例需要访问其他 Google Cloud 资源，则此
服务帐号
还必须有权访问那些 Google Cloud 资源。

> **注意** ：创建具有**仅限单个用户**访问权限的 Agent Platform Workbench 实例时，您的实例将使用 Compute Engine 默认服务帐号完成启动过程。启动过程完成后，指定的用户账号可访问实例。

### 向单个用户授予访问权限

如需向单个用户授予访问权限，请完成以下步骤。

1. [创建 具有以下规范的 Agent Platform Workbench 实例](create-console-quickstart.md)
   ：

  1. 在**创建实例** 对话框的 **IAM 和安全** 部分中，选择**仅限单个用户** 访问模式。
  2. 在**用户电子邮件**字段中，输入要授予访问权限的用户账号。

2. 完成对话框的其余部分，然后点击**创建**。

## 服务账号

在您创建配置了**服务账号** 访问权限的 Agent Platform Workbench 实例时，可以指定一个服务帐号。如果实例需要访问其他
Google 资源，则此服务帐号还必须有权访问这些 Google 资源。

指定服务账号时，请选择以下其中一项：

- 选择 Compute Engine 默认服务账号。
- 指定自定义服务帐号。自定义服务帐号必须与 Agent Platform Workbench 实例位于同一项目中。
  如需创建实例，您必须拥有服务帐号的 `iam.serviceAccounts.actAs` 权限。

要通过服务账号向用户授予访问权限，请为需要访问 JupyterLab 的每位用户的指定服务账号授予 `iam.serviceAccounts.actAs` 权限。

### 通过服务帐号向多个用户授予访问权限

1. [创建 具有以下规范的 Agent Platform Workbench 实例](create-console-quickstart.md)
   ：

  1. 在**创建实例** 对话框的 **IAM 和安全** 部分中，选择**服务账号** 访问模式。
  2. 选择 Compute Engine 默认服务账号或[自定义服务账号](https://docs.cloud.google.com/iam/docs/creating-managing-service-accounts?hl=zh-cn)。

    - 如需使用 Compute Engine 默认服务账号，请选择**使用 Compute Engine 默认服务账号**。
    - 如需使用自定义服务账号，请清除**使用 Compute Engine 默认服务账号**，然后在**服务账号电子邮件地址**字段中输入您的自定义服务账号电子邮件地址。

2. 完成对话框的其余部分，然后点击**创建**。
3. 对于需要访问 JupyterLab 的每个用户，请[为您的服务账号授予 `iam.serviceAccounts.actAs` 权限](https://docs.cloud.google.com/iam/docs/manage-access-service-accounts?hl=zh-cn)。

## 访问模式元数据

您在创建 Agent Platform Workbench 实例期间配置的访问模式将存储在笔记本元数据中。

如果您选择**仅限单个用户** 访问模式，Agent Platform Workbench 会存储 `proxy-mode` 和
`proxy-user-mail` 的值。
以下是单用户访问权限元数据条目的示例：

- `proxy-mode=mail`
- `proxy-user-mail=user@example.com`

如果您选择**服务账号** 访问模式，Agent Platform Workbench 会存储 `proxy-mode=service_account` 元数据条目。

> ****注意****： 不支持更改访问模式元数据，这可能会导致
> JupyterLab 界面无法访问。

## 后续步骤

- [为主账号授予对 Agent Platform Workbench 实例的访问权限。](manage-access.md)
- 如需了解如何授予对其他 Google 资源的访问权限，请参阅
  [管理对 其他资源的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。
