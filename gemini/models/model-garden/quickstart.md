---
title: "在 Model Garden 中测试模型功能"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/quickstart?hl=zh-cn
---

Model Garden 提供了多种选项，可供您快速查看和测试模型功能。对于支持的模型，您可以试用演示园地或启动名为 Model Garden 空间的演示应用，可将这些内容与他人共享以展示模型的功能。

园地由预部署的 Gemini Enterprise Agent Platform [在线预测端点](../../machine-learning/predictions.md)提供支持，不会产生费用。打开支持的模型对应的模型卡片后，您可以使用**试用**面板，通过发送文本提示来快速测试模型的功能。您还可以设置一些最常见的参数，例如温度和输出 token 数量。园地仅限文本输入和输出。

启动空间后，您将获得一个可正常运行的 Web 应用，该应用已准备就绪可供使用，与部署模型并构建应用以使用模型端点相比，所需的手动工作量要少得多。Model Garden 会在 Gemini Enterprise Agent Platform 中部署您选择的模型，并在一个 Cloud Run 实例上部署使用所部署模型端点的示例应用。该应用还可以使用现有端点或 MaaS 端点。

## 准备工作

本教程需要您设置 Google Cloud 项目并启用 Agent Platform API。

1. 如果您想试用 Model Garden Spaces，请[验证 Compute Engine 默认服务账号是否具有启动 Spaces 所需的权限](../../index.md#service-account-roles)。

### 所需的角色

如需在 Model Garden 中测试模型功能，请确保您和 [Compute Engine 默认服务账号](https://docs.cloud.google.com/compute/docs/access/service-accounts?hl=zh-cn#default_service_account)都具有所需的 IAM 角色。

#### 用户所需的角色

如需获得在 Model Garden 中测试模型功能所需的权限，请让您的管理员为您授予 Google Cloud 项目的以下 IAM 角色：

- [Service Usage Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/serviceusage?hl=zh-cn#serviceusage.serviceUsageAdmin) (`roles/serviceusage.serviceUsageAdmin`)
- [Artifact Registry Administrator](https://docs.cloud.google.com/iam/docs/roles-permissions/artifactregistry?hl=zh-cn#artifactregistry.admin) (`roles/artifactregistry.admin`)
- [Cloud Run Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/run?hl=zh-cn#run.admin) (`roles/run.admin`)
- [Storage Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/storage?hl=zh-cn#storage.admin) (`roles/storage.admin`)
- [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.user) (`roles/aiplatform.user`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

#### Compute Engine 默认服务账号所需的角色

[Compute Engine 默认服务账号](https://docs.cloud.google.com/compute/docs/access/service-accounts?hl=zh-cn#default_service_account)用于启动 Spaces。

为确保 Compute Engine 默认服务账号具有启动 Spaces 所需的权限，请让您的管理员向 Compute Engine 默认服务账号授予项目的以下 IAM 角色： Google Cloud

> **重要提示：**您必须向 Compute Engine 默认服务账号（而不是向您的用户账号）授予这些角色。如果未能向正确的主账号授予这些角色，可能会导致权限错误。

- [Vertex AI Service Agent](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.serviceAgent) (`roles/aiplatform.serviceAgent`)
- [Cloud Build 服务账号](https://docs.cloud.google.com/iam/docs/roles-permissions/cloudbuild?hl=zh-cn#cloudbuild.builds.builder) (`roles/cloudbuild.builds.builder`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您的管理员也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)为 Compute Engine 默认服务账号授予所需的权限。

## 试用园地

1. 在 Google Cloud 控制台中，前往支持的模型的模型卡片，例如 **Gemma 2** 模型卡片。

   [前往 Gemma 2](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma2?hl=zh-cn)
2. 如果系统提示，请查看并接受模型许可协议，以访问模型卡片和测试功能。
3. 在**试用**面板中，配置提示和测试参数：

   ![Gemma 2b-it 的试用面板](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/model-garden/images/try-out-gemma.png?hl=zh-cn)

  1. 对于**区域**，接受默认值或选择您的区域。
  2. 对于**端点**，选择**演示园地**。
  3. 在**提示**框中，输入 `Why is the sky blue?`。
  4. 展开**高级选项**部分，然后查看默认参数。

4. 点击**提交**。输出会出现在**提交**按钮下方。

## 试用空间

> **注意：**Spaces 仅适用于不属于组织的父级项目。如需了解如何在没有组织的情况下创建项目，请参阅[创建项目](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects?hl=zh-cn#creating_a_project)。

如需启动模型，请打开支持的模型对应的模型卡片，然后在**试用空间**面板中，点击某个空间以启动它。您需要为部署所用的机器以及托管应用的 Cloud Run 实例付费。

您可以启动包含 Gemini、Gemma、Llama 和 Stable Diffusion 等模型的空间。

### 启动空间

启动空间，以测试和尝试来自示例 Gradio 应用的模型。

1. 在 Google Cloud 控制台中，前往 Model Garden 以查看模型的模型卡片。

   [转到 Model Garden](https://console.cloud.google.com/agent-platform/model-garden?hl=zh-cn)
2. 选择要使用的模型。支持的模型具有**试用空间**面板，例如 **Gemma 3** 模型卡片。

   [前往 Gemma 3](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma3?hl=zh-cn)
3. 点击 rocket_launch **运行**以启动空间。

   > **重要提示：**使用应用时，请勿在提示中包含敏感信息或个人身份信息。

  1. 您可以选择**需要进行身份验证**（通过 [Identity-Aware Proxy](https://docs.cloud.google.com/iap/docs/enabling-cloud-run?hl=zh-cn)）或**允许公开访问**。如需了解详情，请参阅[为首次部署启用 API 并授予权限](../../agent-studio/deploy-vais-prompt.md#enable_apis_for_the_first_deployment_and_grant_permissions)。

  1. 点击**创建新服务**以开始部署。您可以在模型卡片中监控部署状态。

4. 当空间状态变为**准备就绪**后，点击它即可查看有关部署的详细信息。

   为了提供基本保护，Web 应用需要一个密钥，该密钥在提交提示时必须附加到网址中。此密钥在**密钥**字段中提供。

   您可以共享网址，以便其他人也可以试用应用。

   在 Cloud Run 应用的**安全**标签页中，选择**需要进行身份验证**，然后点击**保存**。应用便再也无法通过相应网址访问。访问相应网址会导致 403 错误（禁止访问）。

  1. 点击**打开**可开始使用应用。您可以在应用内向模型发送提示并查看其回答。

  1. 如需关闭对应用的访问权限，请点击**访问权限控制**字段中的 edit **修改**。

## 清理

为避免因本页中使用的资源导致您的 Google Cloud 账号产生费用，请按照以下步骤操作。

### 删除空间

如需清理空间，您必须删除模型资源和 Cloud Run 上的示例应用资源。

#### 删除模型资源

在 Gradio 应用中，您可以删除模型端点以清理 Gemini Enterprise Agent Platform 资源。然后，您需要删除 Cloud Run 服务，以停止并删除 Gradio 应用。

如需手动删除 Gemini Enterprise Agent Platform 资源，请参阅[取消部署模型并删除资源](use-models.md#undeploy)。

#### 删除 Cloud Run 服务

删除与服务相关的资源，包括服务的所有修订版本。删除服务不会删除 Artifact Registry 中的容器映像等项目。如需了解详情，请参阅 Cloud Run 文档中的[管理服务](https://docs.cloud.google.com/run/docs/managing/services?hl=zh-cn)。

1. 在 Google Cloud 控制台中，查看 Cloud Run 服务列表：

   [转到 Cloud Run](https://console.cloud.google.com/run?hl=zh-cn)
2. 找到要删除的服务，然后选择该服务。
3. 点击 delete **删除**。这将删除服务的所有修订版本。

### 删除项目

为了避免产生费用，最简单的方法是删除您为本教程创建的项目。

要删除项目，请执行以下操作：

1. 在 Google Cloud 控制台中，前往**管理资源**页面。

   [转到“管理资源”](https://console.cloud.google.com/iam-admin/projects?hl=zh-cn)
2. 在项目列表中，选择要删除的项目，然后点击**删除**。
3. 在对话框中输入项目 ID，然后点击**关闭**以删除项目。

## 后续步骤

查看 [Model Garden 概览](explore-models.md)。
